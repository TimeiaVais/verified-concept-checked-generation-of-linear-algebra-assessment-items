"""Compare LLM concept labels with trace-derived vectors on the reference set.

Usage (from la-items/, with ANTHROPIC_API_KEY set):

    poetry run python experiments/run_tagging.py --name 2026-12-06-llm-tagging

The calls go to results/<name>/llm_calls.jsonl, and the comparison to results/<name>/tagging.md
and tagging.json.
"""

import argparse
import json
import pathlib
import statistics

from la_items import contracts
from la_items.generation import llm
from la_items.graph import loader
from la_items.reference import agreement, exercises, llm_tagging

PROJECT_DIR = pathlib.Path(__file__).resolve().parents[1]


def _jaccard(first: frozenset[str], second: frozenset[str]) -> float:
    jaccard = len(first & second) / len(first | second)

    return jaccard


def _difference(vector: frozenset[str], label: frozenset[str]) -> str:
    missing = sorted(label - vector)
    extra = sorted(vector - label)
    difference = (
        "збіг"
        if not missing and not extra
        else "; ".join(
            part
            for part in (
                f"бракує {', '.join(missing)}" if missing else "",
                f"зайве {', '.join(extra)}" if extra else "",
            )
            if part
        )
    )

    return difference


def main() -> None:
    """Label every reference exercise with the LLM and write the comparison with the trace."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--name", required=True, help="the run name, used as the results folder")
    parser.add_argument("--model", default=llm.DEFAULT_MODEL)
    parser.add_argument("--effort", default="medium", choices=["low", "medium", "high"])
    arguments = parser.parse_args()
    run_dir = PROJECT_DIR / "results" / arguments.name
    client = llm.LoggedLlmClient(llm.AnthropicClient(arguments.model), run_dir / "llm_calls.jsonl")
    graph = loader.load_graph()
    parameters = llm_tagging.make_llm_parameters(graph, arguments.effort)
    exercise_list = exercises.load_exercises()
    traces = {
        result.exercise_id: result.concept_check.derived.concepts
        for result in agreement.evaluate_reference_set(exercise_list)
    }
    rows = []

    for exercise in exercise_list:
        print(f"{exercise.id}...", flush=True)
        tagged: contracts.ConceptVector = llm_tagging.tag_exercise(
            exercise, client, graph, parameters
        )
        rows.append(
            {
                "id": exercise.id,
                "main_concept": exercise.main_concept,
                "label": sorted(exercise.label.concepts),
                "llm": sorted(tagged.concepts),
                "trace": sorted(traces[exercise.id]),
            }
        )

    lines = [
        f"# Розмітка понять {arguments.name}",
        "",
        f"Модель: {arguments.model}; effort: {arguments.effort}; вправ: {len(rows)}",
        "",
        "| Метод | Точний збіг з міткою | Основне поняття | Середній індекс Жаккара |",
        "|---|---|---|---|",
    ]

    for method, title in (("trace", "Трасування за графом"), ("llm", "Розмітка LLM")):
        vectors = [(frozenset(row[method]), frozenset(row["label"])) for row in rows]
        exact = sum(vector == label for vector, label in vectors)
        main = sum(row["main_concept"] in row[method] for row in rows)
        jaccard = statistics.mean(_jaccard(vector, label) for vector, label in vectors)
        lines.append(f"| {title} | {exact}/{len(rows)} | {main}/{len(rows)} | {jaccard:.3f} |")

    lines += ["", "| Вправа | Мітка | LLM | Трасування |", "|---|---|---|---|"]
    lines += [
        f"| {row['id']} | {', '.join(row['label'])} | "
        f"{_difference(frozenset(row['llm']), frozenset(row['label']))} | "
        f"{_difference(frozenset(row['trace']), frozenset(row['label']))} |"
        for row in rows
    ]
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "tagging.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (run_dir / "tagging.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Результати: {run_dir}")


if __name__ == "__main__":
    main()
