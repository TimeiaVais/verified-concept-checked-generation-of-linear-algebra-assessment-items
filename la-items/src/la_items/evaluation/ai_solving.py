"""The AI solve rate of the brief: whether an LLM answers a verified variant correctly.

An item that an LLM always solves tells little about a student's own work, and a wrong LLM answer
that equals an error-rule distractor shows which concept the mistake belongs to.
"""

import collections.abc
import json

import sympy

from la_items import contracts
from la_items.generation import llm, prompts

__all__ = ["LLM_PARAMETERS_SCHEMA", "PROMPT_NAME", "make_llm_parameters", "solve_variant"]

PROMPT_NAME = "solve_item"
LLM_PARAMETERS_SCHEMA = {
    "type": "object",
    "properties": {"answer": {"type": "array", "items": {"type": "string"}}},
    "required": ["answer"],
    "additionalProperties": False,
}


def make_llm_parameters(effort: str) -> dict[str, object]:
    """Return request fields that force the JSON answer format."""
    parameters: dict[str, object] = {
        "output_config": {
            "effort": effort,
            "format": {"type": "json_schema", "schema": LLM_PARAMETERS_SCHEMA},
        }
    }

    return parameters


def _to_answer(values: list[str], like: sympy.Basic) -> sympy.Basic | None:
    try:
        numbers = [sympy.Rational(value.replace(" ", "")) for value in values]

    # A reply such as "1/0" or "√5" is a wrong answer, not a crash of the measurement.
    except (TypeError, ValueError, ZeroDivisionError):
        return None

    if isinstance(like, sympy.MatrixBase):
        answer: sympy.Basic | None = (
            sympy.ImmutableMatrix(numbers) if len(numbers) == like.rows else None
        )

    else:
        answer = numbers[0] if len(numbers) == 1 else None

    return answer


def solve_variant(
    variant: contracts.Variant,
    client: llm.LoggedLlmClient,
    parameters: collections.abc.Mapping[str, object],
) -> tuple[sympy.Basic | None, bool]:
    """Ask the LLM to solve the Ukrainian question of a variant.

    Parameters
    ----------
    variant : contracts.Variant
        A verified variant.
    client : llm.LoggedLlmClient
        The client; the call is logged.
    parameters : Mapping[str, object]
        Request fields, from `make_llm_parameters`.

    Returns
    -------
    tuple[sympy.Basic | None, bool]
        The LLM's answer in the form of the variant's answer, or None when it has another form,
        and whether it is correct.
    """
    prompt = prompts.render_prompt(
        prompts.load_prompt_template(PROMPT_NAME), {"question": variant.question_uk}
    )
    response = client.complete(prompt, parameters)
    answer = _to_answer(json.loads(response.text)["answer"], variant.answer)
    solved = answer is not None and answer == variant.answer

    return answer, solved
