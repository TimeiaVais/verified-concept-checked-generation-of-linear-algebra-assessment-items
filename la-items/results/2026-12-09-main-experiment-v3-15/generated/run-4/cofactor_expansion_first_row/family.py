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

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(9)]
            parameters = {"A": sympy.ImmutableMatrix(3, 3, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = sympy.Matrix(parameters["A"])
        if A.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "matrix must be 3x3"
            )
        for j in range(3):
            if A[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a first-row entry is zero, so a cofactor term vanishes",
                )
            if A.minor_submatrix(0, j).det() == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "a minor along the first row is zero",
                )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "determinant is zero"
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        rows = ", ".join(
            "[" + ", ".join(str(A[i, j]) for j in range(3)) + "]"
            for i in range(3)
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
        A = sympy.Matrix(parameters["A"])
        return sympy.sympify(A.det())
