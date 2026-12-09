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

    def sample_parameters(self, seed):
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
                "degenerate_parameters", "A must be 2x2."
            )
        for v in A:
            if not v.is_integer or abs(v) > 5:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "Entries must be integers in [-5, 5]."
                )
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        if b == 0 and c == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Diagonal matrix: characteristic polynomial is trivial.",
            )
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Eigenvalues must be real and distinct.",
            )
        if not sympy.sqrt(disc).is_integer:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues should be integers.",
            )
        return None

    def _fmt(self, A):
        return "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])

    def render_question(self, parameters, language):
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
        det_value = determinants.det_2x2(shifted)
        poly = eigenvalues.characteristic_polynomial_2x2(A)
        result = eigenvalues.eigenvalues_2x2(A)
        return result

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        tr = A[0, 0] + A[1, 1]
        det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        s = sympy.sqrt(tr ** 2 - 4 * det)
        vals = [sympy.nsimplify((tr - s) / 2), sympy.nsimplify((tr + s) / 2)]
        vals = sorted(vals, key=lambda v: float(v))
        return sympy.ImmutableMatrix(2, 1, vals)
