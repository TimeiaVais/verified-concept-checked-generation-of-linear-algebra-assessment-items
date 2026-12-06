import json
import pathlib
import shutil

from la_items.evaluation import metrics
from la_items.families import determinants
from la_items.reference import exercises
from la_items.verification import text_readers


def test_family_metrics_on_a_few_seeds() -> None:
    family_metrics = metrics.measure_family(
        determinants.Determinant3x3CofactorRow1(),
        text_readers.DeterminantCofactorTextReader(),
        range(20),
    )

    assert family_metrics.variants == 20
    assert family_metrics.variant_validity == 1.0
    assert family_metrics.text_agreement == 1.0
    assert family_metrics.concept_check_pass == 1.0
    assert family_metrics.distractor_variants == 20
    assert family_metrics.valid_distractor_variants == 20 - sum(
        family_metrics.distractor_problems.values()
    )


def test_same_seeds_give_the_same_metrics() -> None:
    family = determinants.Determinant3x3CofactorRow1()
    reader = text_readers.DeterminantCofactorTextReader()

    assert metrics.measure_family(family, reader, range(10)) == metrics.measure_family(
        family, reader, range(10)
    )


def test_reference_metrics() -> None:
    reference = metrics.measure_reference_set(exercises.load_exercises())

    assert (reference.exercises, reference.book_matches) == (29, 27)
    assert (reference.exact_matches, reference.main_concept_matches) == (27, 29)
    assert set(reference.disagreements) == {"storozhenko-2.45", "storozhenko-2.47"}
    assert 0.95 < reference.mean_jaccard < 1


GENERATED = pathlib.Path(__file__).parents[2] / "generated"


def test_generated_families_are_measured_like_hand_written_ones(tmp_path: pathlib.Path) -> None:
    shutil.copytree(GENERATED / "cramer_2x2_singularity", tmp_path / "cramer_2x2_singularity")

    generated = metrics.measure_generated(tmp_path, range(10))

    assert generated.families == 1
    assert generated.attempts_to_acceptance == {"cramer_2x2_singularity": 3}
    assert generated.family_metrics[0].variants == 10
    assert generated.family_metrics[0].variant_validity == 1.0
    assert metrics.measure_generated(tmp_path / "missing", range(10)).families == 0


def test_metrics_are_written_with_the_run_config(tmp_path: pathlib.Path) -> None:
    family_metrics = metrics.measure_family(
        determinants.Determinant3x3CofactorRow1(),
        text_readers.DeterminantCofactorTextReader(),
        range(3),
    )
    reference = metrics.measure_reference_set(exercises.load_exercises()[:2])

    metrics.write_metrics(
        tmp_path,
        {"name": "test-run", "seeds": "0..2"},
        [family_metrics],
        reference,
        metrics.measure_generated(tmp_path / "none", range(3)),
    )

    record = json.loads((tmp_path / "metrics.json").read_text(encoding="utf-8"))
    assert record["config"] == {"name": "test-run", "seeds": "0..2"}
    assert record["families"][0]["variant_validity"] == 1.0
    assert "Еталонний набір" in (tmp_path / "metrics.md").read_text(encoding="utf-8")
