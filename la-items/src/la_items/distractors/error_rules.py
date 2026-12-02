"""Error-rule distractors: the answers a solution gives when one step makes a typical mistake.

An error rule replaces every step bound to one graph concept with a faulty implementation, so a
distractor produced by it points at a gap in that concept. A rule applies to any solution whose
target includes its concept, across families and blocks.
"""

import collections.abc
import dataclasses
import typing

import sympy

from la_items import contracts
from la_items.steplib import eigenvalues, trace

__all__ = [
    "ERROR_RULES",
    "FaultyStep",
    "diagnose_answer",
    "find_distractor_problem",
    "make_distractors",
]


@dataclasses.dataclass(frozen=True, slots=True)
class FaultyStep:
    """An error rule and the faulty implementation of the steps of its concept."""

    rule: contracts.ErrorRule
    implementation: collections.abc.Callable[..., typing.Any]


def _sign_always_plus(row: int, column: int) -> int:
    sign = 1

    return sign


def _det_2x2_with_plus(matrix: sympy.ImmutableMatrix) -> sympy.Expr:
    determinant = matrix[0, 0] * matrix[1, 1] + matrix[0, 1] * matrix[1, 0]

    return determinant


def _add_lambda_identity(matrix: sympy.ImmutableMatrix) -> sympy.ImmutableMatrix:
    shifted = sympy.ImmutableMatrix(matrix + eigenvalues.LAMBDA * sympy.eye(matrix.rows))

    return shifted


ERROR_RULES: typing.Final = (
    FaultyStep(contracts.ErrorRule("no_sign", "cofactor_sign"), _sign_always_plus),
    FaultyStep(contracts.ErrorRule("det2_plus", "det_2x2"), _det_2x2_with_plus),
    FaultyStep(contracts.ErrorRule("lambda_added", "matrix_linear_ops"), _add_lambda_identity),
)


def make_distractors(
    solve: collections.abc.Callable[[], sympy.Basic], target: contracts.ConceptVector
) -> tuple[list[contracts.Distractor], list[contracts.ErrorRule]]:
    """Run the solution once per applicable error rule.

    Parameters
    ----------
    solve : Callable[[], sympy.Basic]
        The step-library solution of one variant.
    target : contracts.ConceptVector
        The concepts the item requires; a rule applies when its concept is among them.

    Returns
    -------
    tuple[list[contracts.Distractor], list[contracts.ErrorRule]]
        The distractors, and the applicable rules under which the solution failed, for example a
        determinant that became zero.
    """
    distractors: list[contracts.Distractor] = []
    failed: list[contracts.ErrorRule] = []

    for faulty_step in ERROR_RULES:
        if faulty_step.rule.broken_concept in target.concepts:
            with (
                trace.recording(),
                trace.replacing_step(faulty_step.rule.broken_concept, faulty_step.implementation),
            ):
                try:
                    distractors.append(contracts.Distractor(solve(), faulty_step.rule))

                # The mistake can break the method itself, such as a zero pivot or complex roots.
                except (ValueError, ZeroDivisionError):
                    failed.append(faulty_step.rule)

    made = distractors, failed

    return made


def find_distractor_problem(
    correct_answer: sympy.Basic,
    distractors: list[contracts.Distractor],
    failed: list[contracts.ErrorRule],
) -> str | None:
    """Require every applicable rule to give its own wrong answer.

    Parameters
    ----------
    correct_answer : sympy.Basic
        The answer of the correct solution.
    distractors : list[contracts.Distractor]
        The distractors of the variant.
    failed : list[contracts.ErrorRule]
        Rules that gave no answer.

    Returns
    -------
    str | None
        The first problem, or None when the distractors are valid.
    """
    answers = [distractor.answer for distractor in distractors]
    names = [distractor.error_rule.name for distractor in distractors]
    correct = [
        name for name, answer in zip(names, answers, strict=True) if answer == correct_answer
    ]
    repeated = [
        (names[i], names[j])
        for i in range(len(answers))
        for j in range(i + 1, len(answers))
        if answers[i] == answers[j]
    ]

    if failed:
        problem: str | None = f"rule {failed[0].name} gives no answer"

    elif correct:
        problem = f"rule {correct[0]} gives the correct answer"

    elif repeated:
        problem = f"rules {repeated[0][0]} and {repeated[0][1]} give the same answer"

    else:
        problem = None

    return problem


def diagnose_answer(
    student_answer: sympy.Basic, distractors: list[contracts.Distractor]
) -> list[contracts.ErrorRule]:
    """Return the error rules that explain a wrong numeric answer.

    Parameters
    ----------
    student_answer : sympy.Basic
        The answer a student entered.
    distractors : list[contracts.Distractor]
        The distractors of the variant.

    Returns
    -------
    list[contracts.ErrorRule]
        The rules whose answer equals the student's; their concepts are the likely gaps.
    """
    rules = [
        distractor.error_rule for distractor in distractors if distractor.answer == student_answer
    ]

    return rules
