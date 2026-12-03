import random

import sympy

from la_items import contracts
from la_items.steplib import determinants


class CofactorExpansionFirstRow:
    name = "cofactor_expansion_first_row_det3"
    target_concepts = contracts.ConceptVector(
        frozenset({"cofactor_expansion", "cofactor_sign", "det_2x2", "minor"})
    )
    parameter_shapes = {"A": (3, 3)}

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            rows = [[rng.randint(-5, 5) for _ in range(3)] for _ in range(3)]
            params = {"A": sympy.ImmutableMatrix(rows)}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        # every first-row entry must be nonzero so each minor and sign affects the answer
        if any(A[0, j] == 0 for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A zero entry in the first row hides a minor and its cofactor sign.",
            )
        # each 2x2 minor should be nonzero so det_2x2 contributes to every term
        for j in range(3):
            if A.minor(0, j) == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A zero minor in the first row means that term does not affect the answer.",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "The determinant is zero, so the answer is trivial.",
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

    def solve(self, parameters):
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        total = sympy.Integer(0)
        for j in range(3):
            total += (-1) ** j * A[0, j] * A.minor_submatrix(0, j).det()
        return sympy.simplify(total)
