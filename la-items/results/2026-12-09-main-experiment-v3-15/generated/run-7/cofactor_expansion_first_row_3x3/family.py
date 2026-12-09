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
                "degenerate_parameters", "A must be 3x3."
            )
        # Every first-row entry must be nonzero so each minor, sign and
        # 2x2 determinant influences the result.
        if any(A[0, j] == 0 for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A zero in the first row would drop a minor from the expansion.",
            )
        if any(abs(A[i, j]) > 5 for i in range(3) for j in range(3)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Entries must be between -5 and 5."
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The determinant is zero."
            )
        return None

    def render_question(self, parameters, language):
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
        A = sympy.Matrix(parameters["A"])
        return sympy.sympify(A.det())
