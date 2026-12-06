"""The baseline the brief compares against: an LLM labels the reference exercises with concepts.

The trace derives the concept vector from the steps a solution runs; here the LLM reads only the
exercise text, the graph and the labelling rules a human annotator had (ADR-0006).
"""

import collections.abc
import json

from la_items import contracts
from la_items.generation import llm, prompts
from la_items.graph import loader
from la_items.reference import exercises

__all__ = ["PROMPT_NAME", "make_llm_parameters", "tag_exercise"]

PROMPT_NAME = "tag_concepts"


def make_llm_parameters(
    graph: collections.abc.Mapping[str, loader.Concept], effort: str
) -> dict[str, object]:
    """Return request fields that force a JSON list of graph concept ids.

    Parameters
    ----------
    graph : Mapping[str, loader.Concept]
        The concept graph.
    effort : str
        The model effort.

    Returns
    -------
    dict[str, object]
        The `output_config` of the request.
    """
    schema = {
        "type": "object",
        "properties": {
            "concepts": {"type": "array", "items": {"type": "string", "enum": sorted(graph)}}
        },
        "required": ["concepts"],
        "additionalProperties": False,
    }
    parameters: dict[str, object] = {
        "output_config": {"effort": effort, "format": {"type": "json_schema", "schema": schema}}
    }

    return parameters


def _describe_exercise(exercise: exercises.Exercise) -> str:
    matrices = "\n".join(
        f"- {name} = {matrix.tolist()}" for name, matrix in exercise.parameters.items()
    )
    description = f"Section: {exercise.section}\nTask: {exercise.task}\n{matrices}"

    return description


def tag_exercise(
    exercise: exercises.Exercise,
    client: llm.LoggedLlmClient,
    graph: collections.abc.Mapping[str, loader.Concept],
    parameters: collections.abc.Mapping[str, object],
) -> contracts.ConceptVector:
    """Ask the LLM for the concepts of one exercise.

    Parameters
    ----------
    exercise : exercises.Exercise
        The exercise; its label is never shown.
    client : llm.LoggedLlmClient
        The client; the call is logged.
    graph : Mapping[str, loader.Concept]
        The concept graph shown in the prompt.
    parameters : Mapping[str, object]
        Request fields, from `make_llm_parameters`.

    Returns
    -------
    contracts.ConceptVector
        The concepts the LLM named.
    """
    concepts = "\n".join(
        f"- `{concept.id}`: {concept.name_en} ({concept.name_uk})" for concept in graph.values()
    )
    prompt = prompts.render_prompt(
        prompts.load_prompt_template(PROMPT_NAME),
        {"concepts": concepts, "exercise": _describe_exercise(exercise)},
    )
    response = client.complete(prompt, parameters)
    vector = contracts.ConceptVector(frozenset(json.loads(response.text)["concepts"]))

    return vector
