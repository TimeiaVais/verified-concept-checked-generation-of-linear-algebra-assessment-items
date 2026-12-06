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
    parameter_shapes: dict[str, tuple[int, int]] = {"A": (3, 3)}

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
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "zero first-row entry hides a minor and its sign",
                )
            minor_matrix = A.minor_submatrix(0, j)
            if minor_matrix.det() == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "zero minor makes a term vanish",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "determinant is zero"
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
                "Обчисліть визначник матриці A розкладом за першим рядком, "
                f"A = {text}."
            )
        return (
            "Compute det A by cofactor expansion along the first row, "
            f"A = {text}."
        )

    def solve(self, parameters) -> sympy.Basic:
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        return sympy.Integer(parameters["A"].det())
