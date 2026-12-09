"""LLM clients that do not depend on one provider, and the call log every call goes through.

A provider is one small class with `complete(prompt, parameters)`: `AnthropicClient` calls Claude,
and `FileReplayClient` returns replies saved in files, for example pasted from any chat.
"""

import collections.abc
import dataclasses
import datetime
import json
import pathlib
import typing

import anthropic

from la_items import contracts
from la_items.generation import prompts

__all__ = ["AnthropicClient", "FileReplayClient", "LoggedLlmClient"]

DEFAULT_MODEL: typing.Final = "claude-sonnet-5-5"
_FALLBACK_BETA: typing.Final = "server-side-fallback-2026-07-01"


class AnthropicClient:
    """Call a Claude model through the Anthropic API.

    The key is read from the `ANTHROPIC_API_KEY` environment variable and never logged. If the
    model declines, the API runs the same request on a fallback model, and the model that
    actually answered is recorded as `model_version`.

    Parameters
    ----------
    model : str
        The requested model.
    max_tokens : int
        The longest reply, thinking included.
    client : anthropic.Anthropic | None
        The SDK client; a new one by default.
    """

    def __init__(
        self,
        model: str = DEFAULT_MODEL,
        max_tokens: int = 16000,
        client: anthropic.Anthropic | None = None,
    ) -> None:
        self._model = model
        self._max_tokens = max_tokens
        # Long experiments meet the per-minute limit; the SDK waits for retry-after between tries.
        self._client = anthropic.Anthropic(max_retries=8) if client is None else client

    def complete(
        self, prompt: str, parameters: collections.abc.Mapping[str, object]
    ) -> contracts.LlmResponse:
        """Send the prompt as one user message; `parameters` go to the API as they are.

        Parameters
        ----------
        prompt : str
            The prompt.
        parameters : Mapping[str, object]
            Request fields, for example `{"output_config": {"effort": "medium"}}`.

        Returns
        -------
        contracts.LlmResponse
            The text blocks of the reply joined; empty when the model refused.
        """
        message = self._client.beta.messages.create(  # type: ignore[call-overload]
            model=self._model,
            max_tokens=self._max_tokens,
            betas=[_FALLBACK_BETA],
            fallbacks="default",
            messages=[{"role": "user", "content": prompt}],
            **parameters,
        )
        text = "".join(block.text for block in message.content if block.type == "text")
        response = contracts.LlmResponse(text, self._model, message.model)

        return response


class FileReplayClient:
    """Return the text of the given files as replies, one file per call, in order.

    Parameters
    ----------
    response_files : Sequence[pathlib.Path]
        The replies.
    model, model_version : str
        What to record as the model, for example the chat model the replies came from.
    """

    def __init__(
        self,
        response_files: collections.abc.Sequence[pathlib.Path],
        model: str = "replay",
        model_version: str = "files",
    ) -> None:
        self._remaining = list(response_files)
        self._model = model
        self._model_version = model_version

    def complete(
        self, prompt: str, parameters: collections.abc.Mapping[str, object]
    ) -> contracts.LlmResponse:
        """Return the next saved reply; the prompt is ignored.

        Raises
        ------
        RuntimeError
            It raises when no saved reply is left.
        """
        if not self._remaining:
            raise RuntimeError("no saved reply left")
        text = self._remaining.pop(0).read_text(encoding="utf-8")
        response = contracts.LlmResponse(text, self._model, self._model_version)

        return response


class LoggedLlmClient:
    """Send prompts through a client and append every call to a JSON Lines log.

    Parameters
    ----------
    client : contracts.LlmClient
        The client that talks to the model.
    log_path : pathlib.Path
        The log file. Each line is one `contracts.LlmCall`.
    """

    def __init__(self, client: contracts.LlmClient, log_path: pathlib.Path) -> None:
        self._client = client
        self.log_path = log_path

    def complete(
        self, prompt: prompts.RenderedPrompt, parameters: collections.abc.Mapping[str, object]
    ) -> contracts.LlmResponse:
        """Call the model and log the model, version, parameters, full prompt and full reply.

        Parameters
        ----------
        prompt : prompts.RenderedPrompt
            The prompt and the template it came from.
        parameters : Mapping[str, object]
            The call parameters, for example temperature.

        Returns
        -------
        contracts.LlmResponse
            The reply.
        """
        response = self._client.complete(prompt.text, parameters)
        call = contracts.LlmCall(
            timestamp=datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
            model=response.model,
            model_version=response.model_version,
            parameters=dict(parameters),
            prompt_name=prompt.name,
            prompt_sha256=prompt.template_sha256,
            prompt=prompt.text,
            response=response.text,
        )
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

        with self.log_path.open("a", encoding="utf-8") as log:
            log.write(json.dumps(dataclasses.asdict(call), ensure_ascii=False) + "\n")

        return response
