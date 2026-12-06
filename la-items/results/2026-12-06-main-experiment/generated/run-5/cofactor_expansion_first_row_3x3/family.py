import random
from typing import Any

import sympy

from la_items import contracts
from la_items.steplib import determinants


class CofactorExpansionFirstRow:
    name = "cofactor_expansion_first_row_3x3"

    target_concepts = contracts.ConceptVector(
        frozenset({"cofactor_expansion", "cofactor_sign", "det_2x2", "minor"})
    )

    parameter_shapes = {"A": (3, 3)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            rows = [[rng.randint(-5, 5) for _ in range(3)] for _ in range(3)]
            parameters = {"A": sympy.ImmutableMatrix(rows)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters) -> contracts.ParameterProblem | None:
        A = parameters["A"]
        if A.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "matrix must be 3x3"
            )
        for value in A:
            if not value.is_integer or abs(value) > 5:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "entries must be integers in [-5, 5]"
                )
        # every first-row term must contribute: entry and its minor nonzero
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a first-row entry is zero, so its cofactor does not affect the answer",
                )
            sub = A.copy()
            sub.row_del(0)
            sub.col_del(j)
            if sub.det() == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a first-row minor is zero, so it does not affect the answer",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "determinant is zero; degenerate case"
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        text = "[" + ", ".join(
            "[" + ", ".join(str(int(A[i, j])) for j in range(3)) + "]"
            for i in range(3)
        ) + "]"
        if language == "uk":
            return (
                "Обчисліть визначник матриці A розкладом за першим рядком, A = "
                + text + "."
            )
        return (
            "Compute det A by cofactor expansion along the first row, A = "
            + text + "."
        )

    def solve(self, parameters) -> sympy.Basic:
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        total = sympy.Integer(0)
        for j in range(3):
            sub = A.copy()
            sub.row_del(0)
            sub.col_del(j)
            total += (-1) ** j * A[0, j] * (sub[0, 0] * sub[1, 1] - sub[0, 1] * sub[1, 0])
        return sympy.sympify(total)
