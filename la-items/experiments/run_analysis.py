"""Analyse saved results: the concept-check gap and the significance of trace vs LLM labels.

Usage (from la-items/, no LLM calls):

    poetry run python experiments/run_analysis.py --name 2026-12-09-analysis

The concept-check gap is the share of attempts that passed every mathematical stage but failed
the concept check, i.e. families an answer-only check would have accepted. It is read from the
attempt tables of the generation runs. The second part compares exact agreement with the labels of
the trace and of the LLM on the same exercises with the exact McNemar test.
"""

import argparse
import collections
import json
import pathlib

from la_items.evaluation import metrics

PROJECT_DIR = pathlib.Path(__file__).resolve().parents[1]
RUNS = {
    "Версія 1": "2026-12-06-main-experiment",
    "Версія 2": "2026-12-06-main-experiment-v2",
    "Версія 3": "2026-12-06-main-experiment-v3",
    "Версія 3, 15 повторень": "2026-12-09-main-experiment-v3-15",
}
ACCEPTED = "прийнято"
CONCEPT = "concept_check"


def _stages(generation_md: pathlib.Path) -> collections.Counter[str]:
    """Count the stage column of every attempt row: | n | model | stage | reason | detail |."""
    stages: collections.Counter[str] = collections.Counter()
    for line in generation_md.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[0].isdigit():
            stages[cells[2]] += 1

    return stages


def _wrong_variants(solving_md: pathlib.Path) -> set[tuple[str, str]]:
    """Read the (family, seed) rows of the wrong-answer table of a solving run."""
    wrong = set()
    for line in solving_md.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[1].isdigit():
            wrong.add((cells[0], cells[1]))

    return wrong


def _format_share(part: int, whole: int) -> str:
    low, high = metrics.wilson_interval(part, whole)
    share = f"{part}/{whole}; {part / whole:.2f} ({low:.2f}–{high:.2f})".replace(".", ",")

    return share


def main() -> None:
    """Write the analysis of the saved generation and tagging results."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--name", required=True, help="the run name, used as the results folder")
    arguments = parser.parse_args()
    results = PROJECT_DIR / "results"
    lines = [
        f"# Аналіз збережених результатів {arguments.name}",
        "",
        "## Сімейства, які пройшли математичну перевірку, але не концептуальну",
        "",
        "| Запуск | Спроб пройшли математичні етапи | Відхилено концептуальною перевіркою |",
        "|---|---|---|",
    ]
    total_math = total_gap = 0
    for title, run in RUNS.items():
        stages = _stages(results / run / "generation.md")
        passed_math = stages[ACCEPTED] + stages[CONCEPT]
        total_math += passed_math
        total_gap += stages[CONCEPT]
        lines.append(f"| {title} | {passed_math} | {_format_share(stages[CONCEPT], passed_math)} |")
    lines.append(f"| Усього | {total_math} | {_format_share(total_gap, total_math)} |")

    tagging = json.loads((results / "2026-12-06-llm-tagging" / "tagging.json").read_text("utf-8"))
    trace_right = [set(row["trace"]) == set(row["label"]) for row in tagging]
    llm_right = [set(row["llm"]) == set(row["label"]) for row in tagging]
    only_trace = sum(t and not m for t, m in zip(trace_right, llm_right))
    only_llm = sum(m and not t for t, m in zip(trace_right, llm_right))
    p_value = metrics.mcnemar_exact_p(only_trace, only_llm)
    lines += [
        "",
        "## Точний збіг з міткою: трасування і мовна модель (точний тест Мак-Немара)",
        "",
        f"- вправ: {len(tagging)}; трасування: {sum(trace_right)}; мовна модель: {sum(llm_right)}",
        f"- правильно лише трасування: {only_trace}; лише мовна модель: {only_llm}",
        f"- p = {p_value:.2g}",
    ]
    medium = _wrong_variants(results / "2026-12-09-ai-solving" / "solving.md")
    high = _wrong_variants(results / "2026-12-09-ai-solving-high" / "solving.md")
    lines += [
        "",
        "## Розв'язування моделлю: effort medium і high на тих самих 80 варіантах",
        "",
        f"- неправильних відповідей: medium {len(medium)}, high {len(high)}",
        f"- правильно лише з high: {len(medium - high)}; лише з medium: {len(high - medium)}",
        f"- p = {metrics.mcnemar_exact_p(len(medium - high), len(high - medium)):.2g}",
    ]
    out_dir = results / arguments.name
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "analysis.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
