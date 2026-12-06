import random
from typing import Any

import sympy
from la_items import contracts
from la_items.steplib import determinants


class CofactorExpansionFirstRow:
    name = "det3_cofactor_first_row"
    target_concepts = contracts.ConceptVector(
        frozenset({"cofactor_expansion", "cofactor_sign", "det_2x2", "minor"})
    )
    parameter_shapes = {"A": (3, 3)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            rows = [[rng.randint(-5, 5) for _ in range(3)] for _ in range(3)]
            params = {"A": sympy.ImmutableMatrix(rows)}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters) -> "contracts.ParameterProblem | None":
        A = sympy.Matrix(parameters["A"])
        if A.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "matrix must be 3x3"
            )
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a first-row entry is zero, so its cofactor would not affect the answer",
                )
            if A.minor(0, j) == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a first-row minor is zero, so the 2x2 determinant would not affect the answer",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "determinant is zero"
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = sympy.Matrix(parameters["A"])
        rows = ", ".join(
            "[" + ", ".join(str(int(A[i, j])) for j in range(3)) + "]"
            for i in range(3)
        )
        text = "[" + rows + "]"
        if language == "uk":
            return (
                "Обчисліть визначник матриці A розкладом за першим рядком, A = "
                + text
                + "."
            )
        return "Compute det A by cofactor expansion along the first row, A = " + text + "."

    def solve(self, parameters) -> sympy.Basic:
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        return sympy.Matrix(parameters["A"]).det()
