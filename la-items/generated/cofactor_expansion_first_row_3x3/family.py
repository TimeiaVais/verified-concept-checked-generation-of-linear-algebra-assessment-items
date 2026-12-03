import random

import sympy

from la_items import contracts
from la_items.steplib import determinants


class CofactorExpansionFirstRow3x3:
    name = "cofactor_expansion_first_row_3x3"
    target_concepts = contracts.ConceptVector(
        frozenset({"cofactor_expansion", "cofactor_sign", "det_2x2", "minor"})
    )
    parameter_shapes = {"A": (3, 3)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(9)]
            parameters = {"A": sympy.ImmutableMatrix(3, 3, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        matrix = parameters["A"]
        if matrix.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Matrix must be 3x3."
            )
        # Every first-row entry must be nonzero, so every minor and cofactor
        # sign contributes to the expansion.
        if any(matrix[0, j] == 0 for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A zero in the first row removes a cofactor term from the expansion.",
            )
        if matrix.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "Determinant is zero."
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
        m = parameters["A"]
        total = 0
        for j in range(3):
            cols = [c for c in range(3) if c != j]
            minor = m[1, cols[0]] * m[2, cols[1]] - m[1, cols[1]] * m[2, cols[0]]
            total += (-1) ** j * m[0, j] * minor
        return sympy.Integer(total)
