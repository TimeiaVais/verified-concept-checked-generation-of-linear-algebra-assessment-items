import random
from typing import Any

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

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [sympy.Integer(rng.randint(-5, 5)) for _ in range(4)]
            params = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.shape != (2, 2):
            return contracts.ParameterProblem(
                "degenerate_parameters", "A must be 2x2."
            )
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        if any((not v.is_Integer) or abs(int(v)) > 5 for v in (a, b, c, d)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Entries must be integers in [-5, 5]."
            )
        if b == 0 or c == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Triangular matrix: characteristic polynomial is trivial.",
            )
        disc = int((a - d) ** 2 + 4 * b * c)
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Eigenvalues must be real and distinct.",
            )
        root = round(disc ** 0.5)
        if root * root != disc:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues should be integers.",
            )
        return None

    def _fmt(self, A) -> str:
        return "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])

    def render_question(self, parameters, language) -> str:
        m = self._fmt(parameters["A"])
        if language == "uk":
            return (
                "Знайдіть власні значення матриці A за допомогою "
                "характеристичного многочлена, A = " + m + ". "
                "Запишіть їх у порядку зростання."
            )
        return (
            "Find the eigenvalues of A using the characteristic polynomial, "
            "A = " + m + ". List them in increasing order."
        )

    def solve(self, parameters):
        A = parameters["A"]
        shifted = eigenvalues.subtract_lambda_identity(A)
        determinant = determinants.det_2x2(shifted)
        polynomial = eigenvalues.characteristic_polynomial_2x2(A)
        result = eigenvalues.eigenvalues_2x2(A)
        return result

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        roots = []
        for value, mult in A.eigenvals().items():
            roots.extend([value] * int(mult))
        roots = sorted(roots, key=lambda v: float(v))
        return sympy.ImmutableMatrix(len(roots), 1, roots)
