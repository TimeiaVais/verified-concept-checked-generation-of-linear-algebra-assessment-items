import random

import sympy

from la_items import contracts
from la_items.steplib import determinants
from la_items.steplib import eigenvalues


class EigenvaluesViaCharacteristicPolynomial2x2:
    name = "eigenvalues_char_poly_2x2"
    target_concepts = contracts.ConceptVector(
        frozenset(
            {
                "characteristic_polynomial",
                "det_2x2",
                "eigenvalue",
                "matrix_linear_ops",
            }
        )
    )
    parameter_shapes = {"A": (2, 2)}

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            parameters = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        matrix = parameters["A"]
        a, b, c, d = matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]
        if b == 0 and c == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "diagonal matrix: the characteristic polynomial is trivial",
            )
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "eigenvalues are repeated or not real",
            )
        if not sympy.sqrt(disc).is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "eigenvalues are not integers",
            )
        return None

    def _matrix_text(self, matrix) -> str:
        rows = []
        for i in range(matrix.rows):
            rows.append(
                "[" + ", ".join(str(matrix[i, j]) for j in range(matrix.cols)) + "]"
            )
        return "[" + ", ".join(rows) + "]"

    def render_question(self, parameters, language) -> str:
        text = self._matrix_text(parameters["A"])
        if language == "uk":
            return (
                "Знайдіть власні значення матриці A за допомогою "
                "характеристичного многочлена, A = " + text + ". "
                "Запишіть їх у порядку зростання."
            )
        return (
            "Find the eigenvalues of A using the characteristic polynomial, "
            "A = " + text + ". List them in increasing order."
        )

    def solve(self, parameters):
        matrix = parameters["A"]
        shifted = eigenvalues.subtract_lambda_identity(matrix)
        determinant = determinants.det_2x2(shifted)
        polynomial = eigenvalues.characteristic_polynomial_2x2(matrix)
        return eigenvalues.eigenvalues_2x2(matrix)

    def compute_reference_answer(self, parameters):
        matrix = sympy.Matrix(parameters["A"])
        values = sorted(matrix.eigenvals().keys(), key=lambda v: float(v))
        return sympy.ImmutableMatrix(len(values), 1, values)
