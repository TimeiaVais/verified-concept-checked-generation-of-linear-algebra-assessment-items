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

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(9)]
            parameters = {"A": sympy.ImmutableMatrix(3, 3, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if any(A[0, j] == 0 for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A zero in the first row removes a minor from the answer.",
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "The determinant is zero, so the result is uninformative.",
            )
        return None

    def _matrix_text(self, A):
        rows = []
        for i in range(3):
            rows.append("[" + ", ".join(str(A[i, j]) for j in range(3)) + "]")
        return "[" + ", ".join(rows) + "]"

    def render_question(self, parameters, language):
        text = self._matrix_text(parameters["A"])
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
        return sympy.Matrix(A).det()
