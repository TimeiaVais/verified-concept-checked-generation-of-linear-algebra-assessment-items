"""Compute the brief's metrics for the hand-written families, the reference set and generated/.

Usage (from la-items/):

    poetry run python experiments/run_metrics.py --name 2026-12-02-baseline --seeds 200

The results go to results/<name>/metrics.json and metrics.md, with the run configuration.
"""

import argparse
import pathlib

from la_items.evaluation import metrics
from la_items.generation import targets
from la_items.reference import exercises

PROJECT_DIR = pathlib.Path(__file__).resolve().parents[1]


def main() -> None:
    """Parse the arguments and run every measurement."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--name", required=True, help="the run name, used as the results folder")
    parser.add_argument("--seeds", type=int, default=200, help="seeds 0..N-1 per family")
    arguments = parser.parse_args()
    seeds = range(arguments.seeds)
    families = [
        metrics.measure_family(target.example_family(), target.make_reader(), seeds)
        for target in targets.SUPPORTED_TARGETS
    ]
    metrics.write_metrics(
        PROJECT_DIR / "results" / arguments.name,
        {"name": arguments.name, "seeds": f"0..{arguments.seeds - 1}"},
        families,
        metrics.measure_reference_set(exercises.load_exercises()),
        metrics.measure_generated(PROJECT_DIR / "generated", seeds),
    )


if __name__ == "__main__":
    main()
