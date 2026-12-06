import random
from typing import Optional

import sympy

from la_items import contracts
from la_items.steplib import determinants


class CofactorExpansionFirstRow3x3:
    name = "cofactor_expansion_first_row_3x3"
    target_concepts = contracts.ConceptVector(
        frozenset({"cofactor_expansion", "cofactor_sign", "det_2x2", "minor"})
    )
    parameter_shapes = {"A": (3, 3)}

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(9)]
            parameters = {"A": sympy.ImmutableMatrix(3, 3, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters) -> Optional[contracts.ParameterProblem]:
        matrix = parameters["A"]
        # Every first-row entry must be nonzero, so each minor and sign
        # contributes a term to the expansion.
        if any(matrix[0, j] == 0 for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A first-row entry is zero, so one cofactor does not affect the answer.",
            )
        if matrix.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "The determinant is zero, which makes the result a trivial answer.",
            )
        return None

    def render_question(self, parameters, language) -> str:
        matrix = parameters["A"]
        rows = ", ".join(
            "[" + ", ".join(str(matrix[i, j]) for j in range(3)) + "]"
            for i in range(3)
        )
        if language == "uk":
            return (
                "Обчисліть визначник матриці A розкладом за першим рядком, "
                f"A = [{rows}]."
            )
        return (
            "Compute det A by cofactor expansion along the first row, "
            f"A = [{rows}]."
        )

    def solve(self, parameters) -> sympy.Basic:
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        matrix = parameters["A"]
        total = sympy.Integer(0)
        for j in range(3):
            sub = matrix.minor_submatrix(0, j)
            total += (-1) ** j * matrix[0, j] * sub.det()
        return sympy.Integer(total)
