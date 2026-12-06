import json
import pathlib

from la_items.generation import llm
from la_items.graph import loader
from la_items.reference import exercises, llm_tagging


def test_llm_labels_are_read_and_the_label_is_never_shown(tmp_path: pathlib.Path) -> None:
    reply = tmp_path / "reply.json"
    reply.write_text(json.dumps({"concepts": ["det_2x2"]}), encoding="utf-8")
    client = llm.LoggedLlmClient(llm.FileReplayClient([reply]), tmp_path / "calls.jsonl")
    graph = loader.load_graph()
    exercise = exercises.load_exercises()[0]

    vector = llm_tagging.tag_exercise(
        exercise, client, graph, llm_tagging.make_llm_parameters(graph, "medium")
    )

    assert vector.concepts == {"det_2x2"}
    call = json.loads(client.log_path.read_text(encoding="utf-8"))
    assert "[[7, -5], [4, 2]]" in call["prompt"]
    assert "main_concept" not in call["prompt"] and "label:" not in call["prompt"]
    schema = call["parameters"]["output_config"]["format"]["schema"]
    assert set(schema["properties"]["concepts"]["items"]["enum"]) == set(graph)
