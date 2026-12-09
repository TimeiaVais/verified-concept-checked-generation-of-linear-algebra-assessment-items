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
            entries = [rng.randint(-5, 5) for _ in range(9)]
            A = sympy.ImmutableMatrix(3, 3, entries)
            params = {"A": A}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "A must be 3x3.")
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A first-row entry is zero, so its term would vanish.")
        for j in range(3):
            rows = [1, 2]
            cols = [c for c in range(3) if c != j]
            m = A[rows[0], cols[0]] * A[rows[1], cols[1]] - \
                A[rows[0], cols[1]] * A[rows[1], cols[0]]
            if m == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A minor along the first row is zero.")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The determinant is zero.")
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        rows = ", ".join(
            "[" + ", ".join(str(int(A[i, j])) for j in range(3)) + "]"
            for i in range(3)
        )
        text = "[" + rows + "]"
        if language == "uk":
            return ("Обчисліть визначник матриці A розкладом за першим рядком, A = "
                    + text + ".")
        return ("Compute det A by cofactor expansion along the first row, A = "
                + text + ".")

    def solve(self, parameters):
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters):
        return sympy.Matrix(parameters["A"]).det()
