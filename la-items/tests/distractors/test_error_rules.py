import sympy

from la_items import contracts
from la_items.distractors import error_rules
from la_items.families import determinants, eigenvalues, linear_systems
from la_items.steplib import trace

DETERMINANT = determinants.Determinant3x3CofactorRow1()
MATRIX = sympy.ImmutableMatrix([[2, -1, 0], [1, 3, 4], [0, 5, -2]])


def solve_determinant() -> sympy.Basic:
    return DETERMINANT.solve({"A": MATRIX})


def test_rules_replace_one_concept_and_keep_the_trace() -> None:
    with (
        trace.recording() as recorded,
        trace.replacing_step("cofactor_sign", lambda row, column: 1),
    ):
        answer = solve_determinant()

    assert answer == 2 * (-26) + (-1) * (-2) + 0 * 5
    assert recorded.count("cofactor_sign") == 3


def test_determinant_distractors_point_at_their_concepts() -> None:
    distractors, failed = error_rules.make_distractors(
        solve_determinant, DETERMINANT.target_concepts
    )

    answers = {d.error_rule.name: d.answer for d in distractors}
    assert answers == {"no_sign": -50, "det2_plus": 26}
    assert not failed
    assert {d.error_rule.broken_concept for d in distractors} == {"cofactor_sign", "det_2x2"}
    assert error_rules.find_distractor_problem(MATRIX.det(), distractors, failed) is None


def test_only_rules_for_target_concepts_apply() -> None:
    gauss = linear_systems.Solve2x2LinearSystemGaussian()
    parameters = gauss.sample_parameters(0)

    assert error_rules.make_distractors(lambda: gauss.solve(parameters), gauss.target_concepts) == (
        [],
        [],
    )


def test_one_rule_works_across_blocks() -> None:
    family = eigenvalues.Eigenvalues2x2CharacteristicPolynomial()
    parameters = {"A": sympy.ImmutableMatrix([[4, 1], [2, 3]])}

    distractors, _ = error_rules.make_distractors(
        lambda: family.solve(parameters), family.target_concepts
    )

    by_rule = {d.error_rule.name: d.answer for d in distractors}
    assert by_rule["lambda_added"] == sympy.ImmutableMatrix([-5, -2])


def test_problems_are_named() -> None:
    rule_a = contracts.ErrorRule("no_sign", "cofactor_sign")
    rule_b = contracts.ErrorRule("det2_plus", "det_2x2")
    correct = sympy.Integer(5)

    assert "gives no answer" in str(error_rules.find_distractor_problem(correct, [], [rule_a]))
    assert "correct answer" in str(
        error_rules.find_distractor_problem(correct, [contracts.Distractor(correct, rule_a)], [])
    )
    same = [contracts.Distractor(sympy.Integer(1), rule_a), contracts.Distractor(1, rule_b)]
    assert "same answer" in str(error_rules.find_distractor_problem(correct, same, []))


def test_wrong_answer_is_diagnosed() -> None:
    distractors, _ = error_rules.make_distractors(solve_determinant, DETERMINANT.target_concepts)

    (rule,) = error_rules.diagnose_answer(sympy.Integer(26), distractors)

    assert rule.broken_concept == "det_2x2"
    assert error_rules.diagnose_answer(sympy.Integer(999), distractors) == []
