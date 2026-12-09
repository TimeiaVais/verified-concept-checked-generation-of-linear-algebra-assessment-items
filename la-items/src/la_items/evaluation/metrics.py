"""The metrics of the thesis brief (section 7) that can be computed without an LLM.

Families: variant validity, text-program agreement, the concept check pass rate and distractor
validity. Reference set: agreement of trace-derived vectors with the labels, exact and by main
concept, and agreement of answers with the book. Generated families: attempts to acceptance, and
the same family metrics as the hand-written ones.
"""

import ast
import collections
import collections.abc
import dataclasses
import functools
import json
import math
import pathlib
import typing

from la_items import contracts
from la_items.distractors import error_rules
from la_items.generation import static_check, targets
from la_items.reference import agreement, exercises
from la_items.verification import pipeline

__all__ = [
    "FamilyMetrics",
    "GeneratedMetrics",
    "ReferenceMetrics",
    "load_generated_family",
    "measure_family",
    "measure_generated",
    "mcnemar_exact_p",
    "measure_reference_set",
    "wilson_interval",
    "write_metrics",
]


@dataclasses.dataclass(frozen=True, slots=True)
class FamilyMetrics:
    """Verification and distractor results of one family over many seeds."""

    family_name: str
    variants: int
    accepted: int
    failures: dict[str, int]
    text_agreement: float
    concept_check_pass: float
    distractor_variants: int
    valid_distractor_variants: int
    distractor_problems: dict[str, int]

    @property
    def variant_validity(self) -> float:
        """The share of variants that pass every stage."""
        variant_validity = self.accepted / self.variants

        return variant_validity


@dataclasses.dataclass(frozen=True, slots=True)
class ReferenceMetrics:
    """Agreement of the reference set with its labels and with the book's answers."""

    exercises: int
    book_matches: int
    errata: list[str]
    exact_matches: int
    main_concept_matches: int
    mean_jaccard: float
    disagreements: dict[str, dict[str, list[str]]]


@dataclasses.dataclass(frozen=True, slots=True)
class GeneratedMetrics:
    """The record of saved generated families."""

    families: int
    attempts_to_acceptance: dict[str, int]
    family_metrics: list[FamilyMetrics]


def wilson_interval(successes: int, total: int, z: float = 1.96) -> tuple[float, float]:
    """Return the Wilson score interval of a share, 95 % by default.

    It stays inside [0, 1] and is not empty at 0 or `total` successes, unlike the normal
    approximation, which matters for small samples such as 15 of 15.

    Parameters
    ----------
    successes, total : int
        The count of successes and of trials; `total` is positive.
    z : float
        The normal quantile of the confidence level.

    Returns
    -------
    tuple[float, float]
        The lower and upper bound.
    """
    share = successes / total
    centre = (share + z**2 / (2 * total)) / (1 + z**2 / total)
    half = z * (share * (1 - share) / total + z**2 / (4 * total**2)) ** 0.5 / (1 + z**2 / total)
    interval = (max(0.0, centre - half), min(1.0, centre + half))

    return interval


def mcnemar_exact_p(only_first: int, only_second: int) -> float:
    """Return the two-sided exact McNemar p-value for two methods judged on the same items.

    Only the discordant items count: under the null hypothesis each of them is equally likely to
    favour either method, so the smaller count follows Binomial(n, 1/2).

    Parameters
    ----------
    only_first, only_second : int
        The items that only the first, or only the second, method gets right.

    Returns
    -------
    float
        The p-value; 1.0 when there are no discordant items.
    """
    total = only_first + only_second
    tail = sum(math.comb(total, k) for k in range(min(only_first, only_second) + 1)) / 2**total
    p_value = min(1.0, 2 * tail)

    return p_value


def _share(part: int, whole: int) -> float:
    share = part / whole if whole else 0.0

    return share


def measure_family(
    family: contracts.ItemFamily,
    reader: contracts.TextReader,
    seeds: collections.abc.Sequence[int],
) -> FamilyMetrics:
    """Verify every seed and build the distractors of each accepted variant.

    Parameters
    ----------
    family : contracts.ItemFamily
        The family.
    reader : contracts.TextReader
        Its text reader.
    seeds : Sequence[int]
        The seeds.

    Returns
    -------
    FamilyMetrics
        The counts and shares.
    """
    reports = pipeline.verify_family(family, reader, seeds)
    failures = collections.Counter(
        f"{report.failure.stage}: {report.failure.reason}"
        for report in reports
        if report.failure is not None
    )
    reached_text = [report for report in reports if report.variant is not None]
    text_failed = [
        report
        for report in reached_text
        if report.failure is not None and report.failure.stage == "text_program_agreement"
    ]
    reached_concepts = [report for report in reports if report.concept_check is not None]
    concept_passed = [
        report for report in reached_concepts if report.concept_check.is_accepted  # type: ignore[union-attr]
    ]
    problems: collections.Counter[str] = collections.Counter()
    distractor_variants = 0

    for report in reports:
        if report.is_accepted and report.variant is not None:
            distractors, failed = error_rules.make_distractors(
                functools.partial(family.solve, report.variant.parameters), family.target_concepts
            )

            if distractors or failed:
                distractor_variants += 1
                problem = error_rules.find_distractor_problem(
                    report.variant.answer, distractors, failed
                )
                if problem is not None:
                    problems[problem] += 1

    family_metrics = FamilyMetrics(
        family_name=family.name,
        variants=len(reports),
        accepted=sum(report.is_accepted for report in reports),
        failures=dict(sorted(failures.items())),
        text_agreement=_share(len(reached_text) - len(text_failed), len(reached_text)),
        concept_check_pass=_share(len(concept_passed), len(reached_concepts)),
        distractor_variants=distractor_variants,
        valid_distractor_variants=distractor_variants - sum(problems.values()),
        distractor_problems=dict(sorted(problems.items())),
    )

    return family_metrics


def measure_reference_set(
    exercise_list: collections.abc.Sequence[exercises.Exercise],
) -> ReferenceMetrics:
    """Evaluate the reference set against its labels and the book.

    Parameters
    ----------
    exercise_list : Sequence[exercises.Exercise]
        The reference set.

    Returns
    -------
    ReferenceMetrics
        The counts, the mean Jaccard index, and what differs where the vectors disagree.
    """
    results = agreement.evaluate_reference_set(exercise_list)
    jaccards = [
        len(result.concept_check.requested.concepts & result.concept_check.derived.concepts)
        / len(result.concept_check.requested.concepts | result.concept_check.derived.concepts)
        for result in results
    ]
    reference_metrics = ReferenceMetrics(
        exercises=len(results),
        book_matches=sum(result.matches_book for result in results),
        errata=[exercise.id for exercise in exercise_list if exercise.book_erratum],
        exact_matches=sum(result.is_exact_match for result in results),
        main_concept_matches=sum(result.has_main_concept for result in results),
        mean_jaccard=sum(jaccards) / len(jaccards),
        disagreements={
            result.exercise_id: {
                "missing": sorted(result.concept_check.missing),
                "extra": sorted(result.concept_check.extra),
            }
            for result in results
            if not result.is_exact_match
        },
    )

    return reference_metrics


def load_generated_family(family_file: pathlib.Path) -> contracts.ItemFamily:
    """Load the family class of a saved `family.py` and return an instance.

    The code runs in this process: it was accepted, so it already passed the static check and the
    sandbox run.

    Parameters
    ----------
    family_file : pathlib.Path
        The saved module.

    Returns
    -------
    contracts.ItemFamily
        The family.
    """
    source = family_file.read_text(encoding="utf-8")
    family_class = static_check.find_family_class(ast.parse(source))
    if family_class is None:
        raise ValueError(f"no family class in {family_file}")
    namespace: dict[str, typing.Any] = {"__name__": "generated_family"}
    exec(compile(source, str(family_file), "exec"), namespace)  # noqa: S102
    family: contracts.ItemFamily = namespace[family_class.name]()

    return family


def measure_generated(
    generated_dir: pathlib.Path, seeds: collections.abc.Sequence[int]
) -> GeneratedMetrics:
    """Read the attempts of every saved generated family and measure it like a hand-written one.

    Parameters
    ----------
    generated_dir : pathlib.Path
        The `generated/` folder; it may be missing.
    seeds : Sequence[int]
        The seeds each family is verified on.

    Returns
    -------
    GeneratedMetrics
        The number of families, the attempts each one took, and their family metrics.
    """
    family_dirs = sorted(path.parent for path in generated_dir.glob("*/generation.json"))
    records = [
        json.loads((family_dir / "generation.json").read_text(encoding="utf-8"))
        for family_dir in family_dirs
    ]
    families = [load_generated_family(family_dir / "family.py") for family_dir in family_dirs]
    generated_metrics = GeneratedMetrics(
        families=len(records),
        attempts_to_acceptance={
            record["family_name"]: len(record["attempts"]) for record in records
        },
        family_metrics=[
            measure_family(
                family,
                targets.find_supported_target(  # type: ignore[union-attr]
                    family.target_concepts.concepts
                ).make_reader(),
                seeds,
            )
            for family in families
        ],
    )

    return generated_metrics


def _format_family_table(families: list[FamilyMetrics]) -> list[str]:
    lines = [
        "| Сімейство | Варіантів | Коректність варіантів | Узгодженість тексту й програми "
        "| Concept check | Валідність дистракторів |",
        "|---|---|---|---|---|---|",
    ]
    lines += [
        f"| {m.family_name} | {m.variants} | {m.variant_validity:.3f} | {m.text_agreement:.3f} "
        f"| {m.concept_check_pass:.3f} | "
        + (
            f"{_share(m.valid_distractor_variants, m.distractor_variants):.3f} "
            f"({m.valid_distractor_variants}/{m.distractor_variants})"
            if m.distractor_variants
            else "—"
        )
        + " |"
        for m in families
    ]
    lines += ["", "Причини відхилення та проблеми дистракторів:", ""]
    lines += [
        f"- {m.family_name}: {m.failures or 'немає'}; {m.distractor_problems or 'немає'}"
        for m in families
    ]

    return lines


def _format_markdown(
    families: list[FamilyMetrics], reference: ReferenceMetrics, generated: GeneratedMetrics
) -> str:
    lines = ["## Сімейства, написані вручну", "", *_format_family_table(families)]
    lines += [
        "",
        "## Еталонний набір",
        "",
        f"- Вправ: {reference.exercises}",
        f"- Відповідь збігається з книжкою: {reference.book_matches}; опечатки: "
        f"{', '.join(reference.errata) or 'немає'}",
        f"- Точний збіг вектора з міткою: {reference.exact_matches}/{reference.exercises}",
        f"- Основне поняття знайдено: {reference.main_concept_matches}/{reference.exercises}",
        f"- Середній індекс Жаккара: {reference.mean_jaccard:.3f}",
        f"- Розбіжності: {reference.disagreements or 'немає'}",
        "",
        "## Згенеровані сімейства",
        "",
        f"- Збережено: {generated.families}; спроб до прийняття: "
        f"{generated.attempts_to_acceptance or 'немає'}",
        "",
    ]
    if generated.family_metrics:
        lines += _format_family_table(generated.family_metrics)
    markdown = "\n".join(lines) + "\n"

    return markdown


def write_metrics(
    output_dir: pathlib.Path,
    run_config: dict[str, object],
    families: list[FamilyMetrics],
    reference: ReferenceMetrics,
    generated: GeneratedMetrics,
) -> None:
    """Write `metrics.json` and `metrics.md` with the run configuration next to the results.

    Parameters
    ----------
    output_dir : pathlib.Path
        The run's folder under `results/`.
    run_config : dict[str, object]
        The parameters of the run, such as the seeds.
    families, reference, generated
        The measured metrics.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "config": run_config,
        "families": [
            {**dataclasses.asdict(m), "variant_validity": m.variant_validity} for m in families
        ],
        "reference_set": dataclasses.asdict(reference),
        "generated": dataclasses.asdict(generated),
    }
    (output_dir / "metrics.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (output_dir / "metrics.md").write_text(
        f"# Метрики запуску {run_config['name']}\n\n"
        + _format_markdown(families, reference, generated),
        encoding="utf-8",
    )
