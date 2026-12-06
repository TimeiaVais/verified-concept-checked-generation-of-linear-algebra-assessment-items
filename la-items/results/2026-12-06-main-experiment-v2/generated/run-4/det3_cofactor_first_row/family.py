import random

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

    def find_parameter_problem(self, parameters):
        A = sympy.Matrix(parameters["A"])
        # Every first-row entry must be nonzero so each term (sign, minor) affects the answer.
        if any(A[0, j] == 0 for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A first-row entry is zero, so a cofactor term would vanish.",
            )
        for j in range(3):
            sub = A.copy()
            sub.row_del(0)
            sub.col_del(j)
            if sub.det() == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A minor along the first row is zero and would not affect the answer.",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The determinant is zero."
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        text = "[" + ", ".join(
            "[" + ", ".join(str(A[i, j]) for j in range(3)) + "]" for i in range(3)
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
        return sympy.Matrix(parameters["A"]).det()
