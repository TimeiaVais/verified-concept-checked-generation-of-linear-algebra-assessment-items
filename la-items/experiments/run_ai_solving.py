"""Measure the AI solve rate: an LLM solves verified variants of generated families.

Usage (from la-items/, with ANTHROPIC_API_KEY set):

    poetry run python experiments/run_ai_solving.py --name 2026-12-09-ai-solving \
        --families results/2026-12-06-main-experiment-v3/generated/run-1 --seeds 20

Every family folder under --families is measured on seeds 0..N-1. The calls go to
results/<name>/llm_calls.jsonl, and the solve rates and wrong answers to results/<name>/solving.md.
A wrong answer that equals an error-rule distractor is listed with that rule.
"""

import argparse
import functools
import pathlib

from la_items.distractors import error_rules
from la_items.evaluation import ai_solving, metrics
from la_items.generation import llm, targets
from la_items.verification import pipeline

PROJECT_DIR = pathlib.Path(__file__).resolve().parents[1]


def _show(answer: object) -> object:
    shown = answer.tolist() if hasattr(answer, "tolist") else answer

    return shown


def main() -> None:
    """Ask the LLM to solve every verified variant and write the solve rates."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--name", required=True, help="the run name, used as the results folder")
    parser.add_argument("--families", required=True, type=pathlib.Path, help="a run-k folder")
    parser.add_argument("--model", default=llm.DEFAULT_MODEL)
    parser.add_argument("--effort", default="medium", choices=["low", "medium", "high"])
    parser.add_argument("--seeds", type=int, default=20, help="seeds 0..N-1 per family")
    arguments = parser.parse_args()
    run_dir = PROJECT_DIR / "results" / arguments.name
    client = llm.LoggedLlmClient(llm.AnthropicClient(arguments.model), run_dir / "llm_calls.jsonl")
    parameters = ai_solving.make_llm_parameters(arguments.effort)
    lines = [
        f"# Розв'язування завдань моделлю {arguments.name}",
        "",
        f"Модель: {arguments.model}; effort: {arguments.effort}; сімейства: "
        f"{arguments.families}; seeds: 0..{arguments.seeds - 1}",
        "",
        "| Сімейство | Розв'язано | 95 % інтервал |",
        "|---|---|---|",
    ]
    wrong_lines: list[str] = []
    solved_total = asked_total = 0

    for family_file in sorted(arguments.families.glob("*/family.py")):
        family = metrics.load_generated_family(family_file)
        target = targets.find_supported_target(family.target_concepts.concepts)
        assert target is not None, family.name
        solved = asked = 0

        for seed in range(arguments.seeds):
            report = pipeline.verify_variant(family, target.make_reader(), seed)
            if not report.is_accepted or report.variant is None:
                continue
            variant = report.variant
            answer, is_solved = ai_solving.solve_variant(variant, client, parameters)
            asked += 1
            solved += is_solved
            print(f"{family.name}, seed {seed}: {'так' if is_solved else 'ні'}", flush=True)

            if not is_solved:
                distractors, _ = error_rules.make_distractors(
                    functools.partial(family.solve, variant.parameters), family.target_concepts
                )
                rules = [rule.name for rule in error_rules.diagnose_answer(answer, distractors)]
                wrong_lines.append(
                    f"| {family.name} | {seed} | {_show(variant.answer)} | {_show(answer)} "
                    f"| {', '.join(rules) or '—'} |"
                )

        low, high = metrics.wilson_interval(solved, max(asked, 1))
        lines.append(f"| {family.name} | {solved}/{asked} | {low:.2f}–{high:.2f} |")
        solved_total += solved
        asked_total += asked

    low, high = metrics.wilson_interval(solved_total, max(asked_total, 1))
    lines.append(f"| Усього | {solved_total}/{asked_total} | {low:.2f}–{high:.2f} |")
    lines += [
        "",
        "Неправильні відповіді:",
        "",
        "| Сімейство | Seed | Правильна відповідь | Відповідь моделі | Правило помилки |",
        "|---|---|---|---|---|",
        *(wrong_lines or ["| — | | | | |"]),
    ]
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "solving.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Результати: {run_dir}")


if __name__ == "__main__":
    main()
