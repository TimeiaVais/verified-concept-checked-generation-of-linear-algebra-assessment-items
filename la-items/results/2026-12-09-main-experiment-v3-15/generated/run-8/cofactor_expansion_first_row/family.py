import random

import sympy
from la_items import contracts
from la_items.steplib import determinants


class CofactorExpansionFirstRow:
    name = "cofactor_expansion_first_row"
    target_concepts = contracts.ConceptVector(
        frozenset({"cofactor_expansion", "cofactor_sign", "det_2x2", "minor"})
    )
    parameter_shapes = {"A": (3, 3)}

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            rows = [[rng.randint(-5, 5) for _ in range(3)] for _ in range(3)]
            parameters = {"A": sympy.ImmutableMatrix(rows)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Matrix must be 3x3.")
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A first-row entry is zero, so its cofactor would not affect the answer.")
            if A.minor(0, j) == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A first-row minor is zero, so it would not affect the answer.")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The determinant is zero.")
        return None

    def _matrix_text(self, A):
        rows = ["[" + ", ".join(str(A[i, j]) for j in range(3)) + "]" for i in range(3)]
        return "[" + ", ".join(rows) + "]"

    def render_question(self, parameters, language):
        text = self._matrix_text(parameters["A"])
        if language == "uk":
            return ("Обчисліть визначник матриці A розкладом за першим рядком, A = "
                    + text + ".")
        return ("Compute det A by cofactor expansion along the first row, A = "
                + text + ".")

    def solve(self, parameters):
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        total = 0
        for j in range(3):
            total += (-1) ** j * A[0, j] * A.minor(0, j)
        return sympy.simplify(total)
