import random

import sympy
from la_items import contracts
from la_items.steplib import determinants, eigenvalues


class EigenvaluesViaCharPoly2x2:
    name = "eigenvalues_via_char_poly_2x2"
    target_concepts = contracts.ConceptVector(
        frozenset({
            "characteristic_polynomial",
            "det_2x2",
            "eigenvalue",
            "matrix_linear_ops",
        })
    )
    parameter_shapes = {"A": (2, 2)}

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            params = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.shape != (2, 2):
            return contracts.ParameterProblem(
                "degenerate_parameters", "A must be 2x2")
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "eigenvalues must be real and distinct")
        r = sympy.sqrt(disc)
        if not r.is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "discriminant must be a perfect square")
        return None

    def _fmt(self, A):
        return "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])

    def render_question(self, parameters, language) -> str:
        m = self._fmt(parameters["A"])
        if language == "uk":
            return ("Знайдіть власні значення матриці A за допомогою "
                    "характеристичного многочлена, A = " + m +
                    ". Запишіть їх у порядку зростання.")
        return ("Find the eigenvalues of A using the characteristic "
                "polynomial, A = " + m +
                ". List them in increasing order.")

    def solve(self, parameters):
        A = parameters["A"]
        shifted = eigenvalues.subtract_lambda_identity(A)
        determinants.det_2x2(A)
        eigenvalues.characteristic_polynomial_2x2(A)
        return eigenvalues.eigenvalues_2x2(A)

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        lam = sympy.Symbol("lam")
        poly = (A - lam * sympy.eye(2)).det()
        roots = []
        for root, mult in sympy.roots(sympy.Poly(poly, lam)).items():
            roots.extend([root] * mult)
        roots = sorted(roots)
        return sympy.ImmutableMatrix(2, 1, roots)
