import random

import sympy

from la_items import contracts
from la_items.steplib import determinants
from la_items.steplib import eigenvalues


class EigenvaluesViaCharPoly2x2:
    name = "eigenvalues_via_char_poly_2x2"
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
        a, b, c, d = (int(matrix[0, 0]), int(matrix[0, 1]),
                      int(matrix[1, 0]), int(matrix[1, 1]))
        for value in (a, b, c, d):
            if value < -5 or value > 5:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "entry out of range")
        disc = (a - d) ** 2 + 4 * b * c
        if disc < 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "no real eigenvalues")
        if disc == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "repeated eigenvalue")
        root, exact = sympy.integer_nthroot(disc, 2)
        if not exact:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers")
        if (a + d + root) % 2 != 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers")
        return None

    def render_question(self, parameters, language) -> str:
        m = parameters["A"]
        text = "[[{}, {}], [{}, {}]]".format(
            int(m[0, 0]), int(m[0, 1]), int(m[1, 0]), int(m[1, 1]))
        if language == "uk":
            return ("Знайдіть власні значення матриці A за допомогою "
                    "характеристичного многочлена, A = " + text +
                    ". Запишіть їх у порядку зростання.")
        return ("Find the eigenvalues of A using the characteristic "
                "polynomial, A = " + text + ". List them in increasing order.")

    def solve(self, parameters):
        matrix = parameters["A"]
        shifted = eigenvalues.subtract_lambda_identity(matrix)
        determinants.det_2x2(shifted)
        eigenvalues.characteristic_polynomial_2x2(matrix)
        return eigenvalues.eigenvalues_2x2(matrix)

    def compute_reference_answer(self, parameters):
        matrix = parameters["A"]
        lam = sympy.Symbol("lam")
        poly = (matrix - lam * sympy.eye(2)).det()
        roots = sorted(sympy.roots(sympy.Poly(poly, lam)).keys())
        return sympy.ImmutableMatrix(len(roots), 1, roots)
