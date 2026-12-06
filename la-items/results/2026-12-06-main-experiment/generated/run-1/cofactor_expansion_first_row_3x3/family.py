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

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            rows = [[rng.randint(-5, 5) for _ in range(3)] for _ in range(3)]
            parameters = {"A": sympy.ImmutableMatrix(rows)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        matrix = sympy.ImmutableMatrix(parameters["A"])
        if matrix.shape != (3, 3):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Matrix must be 3x3."
            )
        # every first-row entry must contribute to the expansion
        for j in range(3):
            if matrix[0, j] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A first-row entry is zero, so a cofactor term vanishes.",
                )
            minor = matrix.minor_submatrix(0, j).det()
            if minor == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters",
                    "A minor along the first row is zero.",
                )
        if matrix.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The determinant is zero."
            )
        return None

    def render_question(self, parameters, language) -> str:
        matrix = sympy.ImmutableMatrix(parameters["A"])
        rows = ", ".join(
            "[" + ", ".join(str(int(matrix[i, j])) for j in range(3)) + "]"
            for i in range(3)
        )
        text = "[" + rows + "]"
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
        matrix = sympy.ImmutableMatrix(parameters["A"])
        total = 0
        for j in range(3):
            sub = matrix.minor_submatrix(0, j)
            total += (-1) ** j * matrix[0, j] * sub.det()
        return sympy.Integer(total)
