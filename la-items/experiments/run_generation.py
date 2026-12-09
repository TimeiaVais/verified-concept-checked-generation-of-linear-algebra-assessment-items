"""Generate families with Claude for the supported targets, through the repair loop.

Usage (from la-items/, with ANTHROPIC_API_KEY set):

    poetry run python experiments/run_generation.py --name 2026-12-03-smoke \
        --target determinant_3x3_cofactor_row_1 --max-attempts 1

Every call goes to results/<name>/llm_calls.jsonl, each target's attempts to
results/<name>/generation.md, and accepted families to generated/<family name>/.

With --repeats N > 1 (the main experiment) each target is generated N times, accepted families
go to results/<name>/generated/run-<k>/, and generation.md starts with a summary per target:
acceptance, attempts, and the metrics of the accepted families on the same seeds.
"""

import argparse
import collections
import pathlib
import statistics

from la_items import contracts
from la_items.evaluation import metrics
from la_items.generation import llm, loop, targets

PROJECT_DIR = pathlib.Path(__file__).resolve().parents[1]
TARGETS = {target.example_family().name: target for target in targets.SUPPORTED_TARGETS}


def _format_result(name: str, result: loop.GenerationResult) -> list[str]:
    lines = [
        f"## {name}",
        "",
        "| Спроба | Модель | Етап | Причина | Деталі |",
        "|---|---|---|---|---|",
    ]
    lines += [
        f"| {attempt.number} | {attempt.model_version} | "
        + (
            "прийнято | — | — |"
            if attempt.failure is None
            else f"{attempt.failure.stage} | {attempt.failure.reason} | "
            f"{attempt.failure.detail[:200].replace('|', '/').replace(chr(10), ' ')} |"
        )
        for attempt in result.attempts
    ]
    lines += ["", f"Результат: {'прийнято' if result.accepted else 'не прийнято'}", ""]

    return lines


def _format_summary(
    runs: dict[str, list[tuple[loop.GenerationResult, metrics.FamilyMetrics | None]]],
) -> list[str]:
    lines = [
        "## Підсумок",
        "",
        "| Ціль | Прийнято | 95 % інтервал | Спроб до прийняття (сер.) "
        "| Коректність варіантів (сер.) | Валідність дистракторів (сер.) |",
        "|---|---|---|---|---|---|",
    ]
    rejections: collections.Counter[str] = collections.Counter()
    accepted_total = 0

    # The summary is rewritten after every target, so later targets may have no runs yet.
    for name, target_runs in ((name, r) for name, r in runs.items() if r):
        accepted = [(result, m) for result, m in target_runs if m is not None]
        attempts = [len(result.attempts) for result, _ in accepted]
        validity = [m.variant_validity for _, m in accepted if m is not None]
        distractors = [
            m.valid_distractor_variants / m.distractor_variants
            for _, m in accepted
            if m is not None and m.distractor_variants
        ]
        low, high = metrics.wilson_interval(len(accepted), len(target_runs))
        accepted_total += len(accepted)
        lines.append(
            f"| {name} | {len(accepted)}/{len(target_runs)} | {low:.2f}–{high:.2f} | "
            f"{statistics.mean(attempts) if attempts else 0:.2f} | "
            f"{statistics.mean(validity) if validity else 0:.3f} | "
            + (f"{statistics.mean(distractors):.3f} |" if distractors else "— |")
        )
        rejections.update(
            f"{attempt.failure.stage}: {attempt.failure.reason}"
            for result, _ in target_runs
            for attempt in result.attempts
            if attempt.failure is not None
        )

    total = sum(len(target_runs) for target_runs in runs.values())
    low, high = metrics.wilson_interval(accepted_total, max(total, 1))
    lines.append(f"| Усього | {accepted_total}/{total} | {low:.2f}–{high:.2f} | | | |")
    lines += ["", "Відхилені спроби за етапом і причиною:", ""]
    lines += [f"- {reason}: {count}" for reason, count in rejections.most_common()] or ["- немає"]
    lines.append("")

    return lines


def main() -> None:
    """Parse the arguments, run the repair loop for each target, and write the results."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--name", required=True, help="the run name, used as the results folder")
    parser.add_argument(
        "--target", action="append", choices=sorted(TARGETS), help="repeatable; all by default"
    )
    parser.add_argument("--model", default=llm.DEFAULT_MODEL)
    parser.add_argument("--effort", default="medium", choices=["low", "medium", "high"])
    parser.add_argument("--max-attempts", type=int, default=3)
    parser.add_argument("--seeds", type=int, default=200, help="seeds 0..N-1 per reply")
    parser.add_argument("--repeats", type=int, default=1, help="generations per target")
    arguments = parser.parse_args()
    run_dir = PROJECT_DIR / "results" / arguments.name
    client = llm.LoggedLlmClient(llm.AnthropicClient(arguments.model), run_dir / "llm_calls.jsonl")
    lines = [
        f"# Генерування {arguments.name}",
        "",
        f"Модель: {arguments.model}; effort: {arguments.effort}; "
        f"спроб: до {arguments.max_attempts}; seeds: 0..{arguments.seeds - 1}; "
        f"повторів: {arguments.repeats}",
        "",
    ]
    details: list[str] = []
    runs: dict[str, list[tuple[loop.GenerationResult, metrics.FamilyMetrics | None]]] = {
        name: [] for name in arguments.target or sorted(TARGETS)
    }

    for repeat in range(1, arguments.repeats + 1):
        generated_dir = (
            PROJECT_DIR / "generated"
            if arguments.repeats == 1
            else run_dir / "generated" / f"run-{repeat}"
        )

        for name in runs:
            print(f"{name}, повтор {repeat}: генерування...", flush=True)
            result = loop.generate_family(
                contracts.ConceptVector(TARGETS[name].concepts),
                client,
                max_attempts=arguments.max_attempts,
                seeds=range(arguments.seeds),
                llm_parameters={"output_config": {"effort": arguments.effort}},
            )
            family_metrics = None

            for attempt in result.attempts:
                outcome = (
                    "прийнято"
                    if attempt.failure is None
                    else f"{attempt.failure.stage}: {attempt.failure.reason}"
                )
                print(f"  спроба {attempt.number}: {outcome}", flush=True)

            if result.accepted is not None:
                family_dir = loop.save_generated_family(result, generated_dir)
                family_metrics = metrics.measure_family(
                    metrics.load_generated_family(family_dir / "family.py"),
                    TARGETS[name].make_reader(),
                    range(arguments.seeds),
                )
                print(f"  збережено в {family_dir}", flush=True)

            runs[name].append((result, family_metrics))
            details += _format_result(f"{name}, повтор {repeat}", result)
            # Rewritten after every target, so an interrupted run keeps what it has.
            run_dir.mkdir(parents=True, exist_ok=True)
            summary = _format_summary(runs) if arguments.repeats > 1 else []
            (run_dir / "generation.md").write_text(
                "\n".join(lines + summary + details), encoding="utf-8"
            )

    print(f"Результати: {run_dir}")


if __name__ == "__main__":
    main()
