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
        A = parameters["A"]
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        disc = (a + d) ** 2 - 4 * (a * d - b * c)
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Need two distinct real eigenvalues.",
            )
        root = sympy.sqrt(disc)
        if not root.is_rational:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues should be integers or rationals.",
            )
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        m = "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])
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
        det_value = determinants.det_2x2(A)
        poly = eigenvalues.characteristic_polynomial_2x2(A)
        result = eigenvalues.eigenvalues_2x2(A)
        return result

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        vals = sorted(sympy.Matrix(A).eigenvals().keys(), key=lambda v: float(v))
        return sympy.ImmutableMatrix(len(vals), 1, vals)
