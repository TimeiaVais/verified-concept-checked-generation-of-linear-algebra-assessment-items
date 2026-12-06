import random

import sympy

from la_items import contracts
from la_items.steplib import determinants
from la_items.steplib import eigenvalues


class EigenvaluesViaCharacteristicPolynomial2x2:
    name = "eigenvalues_via_characteristic_polynomial_2x2"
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

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            parameters = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        matrix = parameters["A"]
        if matrix.shape != (2, 2):
            return contracts.ParameterProblem(
                "degenerate_parameters", "matrix must be 2x2"
            )
        a, b, c, d = matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "eigenvalues must be two distinct real numbers",
            )
        root = sympy.sqrt(disc)
        if not root.is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues must be integers"
            )
        return None

    def render_question(self, parameters, language):
        m = parameters["A"]
        text = "[[{}, {}], [{}, {}]]".format(m[0, 0], m[0, 1], m[1, 0], m[1, 1])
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
        determinants.det_2x2(shifted)
        eigenvalues.characteristic_polynomial_2x2(matrix)
        return eigenvalues.eigenvalues_2x2(matrix)

    def compute_reference_answer(self, parameters):
        matrix = sympy.Matrix(parameters["A"])
        lam = sympy.Symbol("lam")
        poly = (matrix - lam * sympy.eye(2)).det()
        roots = sorted(sympy.solve(sympy.expand(poly), lam))
        return sympy.ImmutableMatrix(len(roots), 1, roots)
