import json
import pathlib

import pytest

from la_items.evaluation import ai_solving
from la_items.generation import llm, targets
from la_items.verification import pipeline


def solve_with_reply(tmp_path: pathlib.Path, target_index: int, answer: list[str]) -> tuple:
    reply = tmp_path / "reply.json"
    reply.write_text(json.dumps({"answer": answer}), encoding="utf-8")
    client = llm.LoggedLlmClient(llm.FileReplayClient([reply]), tmp_path / "calls.jsonl")
    target = targets.SUPPORTED_TARGETS[target_index]
    variant = pipeline.verify_variant(target.example_family(), target.make_reader(), 0).variant
    assert variant is not None

    return ai_solving.solve_variant(variant, client, ai_solving.make_llm_parameters("low"))


@pytest.mark.parametrize(
    ("target_index", "answer", "solved"),
    [
        (0, ["68"], True),
        (0, ["-68"], False),
        (1, ["3", "2"], True),
        (1, ["2", "3"], False),
        (3, ["1", "5"], True),
        (3, ["√5"], False),
        (1, ["3"], False),
    ],
)
def test_answers_are_compared_in_the_variant_form(
    tmp_path: pathlib.Path, target_index: int, answer: list[str], solved: bool
) -> None:
    assert solve_with_reply(tmp_path, target_index, answer)[1] is solved


def test_the_question_is_sent_in_ukrainian(tmp_path: pathlib.Path) -> None:
    solve_with_reply(tmp_path, 0, ["68"])

    call = json.loads((tmp_path / "calls.jsonl").read_text(encoding="utf-8"))
    assert "Обчисліть визначник" in call["prompt"]
    assert "68" not in call["prompt"].split("A = ")[0]
