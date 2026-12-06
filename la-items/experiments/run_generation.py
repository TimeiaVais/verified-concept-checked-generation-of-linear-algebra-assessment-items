"""Generate families with Claude for the supported targets, through the repair loop.

Usage (from la-items/, with ANTHROPIC_API_KEY set):

    poetry run python experiments/run_generation.py --name 2026-12-03-smoke \
        --target determinant_3x3_cofactor_row_1 --max-attempts 1

Every call goes to results/<name>/llm_calls.jsonl, each target's attempts to
results/<name>/generation.md, and accepted families to generated/<family name>/.
"""

import argparse
import pathlib

from la_items import contracts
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
    arguments = parser.parse_args()
    run_dir = PROJECT_DIR / "results" / arguments.name
    client = llm.LoggedLlmClient(llm.AnthropicClient(arguments.model), run_dir / "llm_calls.jsonl")
    lines = [
        f"# Генерування {arguments.name}",
        "",
        f"Модель: {arguments.model}; effort: {arguments.effort}; "
        f"спроб: до {arguments.max_attempts}; seeds: 0..{arguments.seeds - 1}",
        "",
    ]

    for name in arguments.target or sorted(TARGETS):
        print(f"{name}: генерування...", flush=True)
        result = loop.generate_family(
            contracts.ConceptVector(TARGETS[name].concepts),
            client,
            max_attempts=arguments.max_attempts,
            seeds=range(arguments.seeds),
            llm_parameters={"output_config": {"effort": arguments.effort}},
        )

        for attempt in result.attempts:
            outcome = (
                "прийнято"
                if attempt.failure is None
                else f"{attempt.failure.stage}: {attempt.failure.reason}"
            )
            print(f"  спроба {attempt.number}: {outcome}", flush=True)

        if result.accepted is not None:
            print(f"  збережено в {loop.save_generated_family(result, PROJECT_DIR / 'generated')}")
        lines += _format_result(name, result)

    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "generation.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Результати: {run_dir}")


if __name__ == "__main__":
    main()
