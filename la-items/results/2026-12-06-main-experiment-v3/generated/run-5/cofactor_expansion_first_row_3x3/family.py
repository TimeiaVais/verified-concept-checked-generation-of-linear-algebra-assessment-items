import random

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
            entries = [rng.randint(-5, 5) for _ in range(9)]
            parameters = {"A": sympy.ImmutableMatrix(3, 3, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A first-row entry is zero, so its minor and cofactor sign do not affect the answer.",
                )
        for j in range(3):
            if A.minor(0, j) == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A first-row minor is zero, so it does not affect the answer.",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "The determinant is zero; avoid a trivial answer.",
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        rows = ", ".join(
            "[" + ", ".join(str(A[i, j]) for j in range(3)) + "]" for i in range(3)
        )
        text = "[" + rows + "]"
        if language == "uk":
            return (
                "Обчисліть визначник матриці A розкладом за першим рядком, A = "
                + text
                + "."
            )
        return (
            "Compute det A by cofactor expansion along the first row, A = "
            + text
            + "."
        )

    def solve(self, parameters) -> sympy.Basic:
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = parameters["A"]
        total = 0
        for j in range(3):
            total += (-1) ** j * A[0, j] * A.minor(0, j)
        return sympy.sympify(total)
