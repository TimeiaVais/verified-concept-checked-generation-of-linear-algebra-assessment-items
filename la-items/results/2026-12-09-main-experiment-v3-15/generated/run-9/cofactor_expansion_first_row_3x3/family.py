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

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(9)]
            parameters = {"A": sympy.ImmutableMatrix(3, 3, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = sympy.Matrix(parameters["A"])
        # Every first-row entry must contribute to the expansion.
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a first-row entry is zero, so its minor and sign do not affect the answer",
                )
        # Every minor along the first row must be nonzero to matter.
        for j in range(3):
            rows = [1, 2]
            cols = [c for c in range(3) if c != j]
            m = A[rows, cols].det()
            if m == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a first-row minor is zero, so it does not affect the answer",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "the determinant is zero"
            )
        return None

    def _matrix_text(self, parameters):
        A = parameters["A"]
        rows = []
        for i in range(3):
            rows.append("[" + ", ".join(str(A[i, j]) for j in range(3)) + "]")
        return "[" + ", ".join(rows) + "]"

    def render_question(self, parameters, language) -> str:
        text = self._matrix_text(parameters)
        if language == "uk":
            return (
                "Обчисліть визначник матриці A розкладом за першим рядком, A = "
                + text
                + "."
            )
        return "Compute det A by cofactor expansion along the first row, A = " + text + "."

    def solve(self, parameters):
        return determinants.cofactor_expansion(parameters["A"])

    def compute_reference_answer(self, parameters):
        return sympy.Matrix(parameters["A"]).det()
