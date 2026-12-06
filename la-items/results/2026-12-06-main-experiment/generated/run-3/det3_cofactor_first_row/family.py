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
        A = parameters["A"]
        if A.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "matrix must be 3x3"
            )
        # every first-row entry must be nonzero, so every minor and sign
        # contributes to the expansion
        if any(A[0, j] == 0 for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "a zero in the first row removes a cofactor term from the answer",
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "determinant is zero"
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        body = ", ".join(
            "[" + ", ".join(str(int(A[i, j])) for j in range(3)) + "]"
            for i in range(3)
        )
        text = "[" + body + "]"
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
        A = parameters["A"]
        total = sympy.Integer(0)
        for j in range(3):
            rows = [r for r in range(3) if r != 0]
            cols = [c for c in range(3) if c != j]
            sub = sympy.Matrix(2, 2, lambda a, b: A[rows[a], cols[b]])
            total += (-1) ** j * A[0, j] * (sub[0, 0] * sub[1, 1] - sub[0, 1] * sub[1, 0])
        return sympy.Integer(total)
