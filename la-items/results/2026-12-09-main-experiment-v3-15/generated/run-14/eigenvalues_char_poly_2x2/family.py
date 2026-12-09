import random

import sympy
from la_items import contracts
from la_items.steplib import determinants, eigenvalues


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
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        for v in (a, b, c, d):
            if abs(v) > 5:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "entries out of range"
                )
        if b == 0 or c == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "matrix is triangular, the characteristic polynomial is trivial",
            )
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "eigenvalues are repeated or not real"
            )
        root = sympy.integer_nthroot(int(disc), 2)
        if not root[1]:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        if (int(a) + int(d) + root[0]) % 2 != 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        return None

    def _matrix_text(self, A):
        return "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])

    def render_question(self, parameters, language):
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
        A = parameters["A"]
        shifted = eigenvalues.subtract_lambda_identity(A)
        poly = eigenvalues.characteristic_polynomial_2x2(A)
        det_value = determinants.det_2x2(shifted)
        return eigenvalues.eigenvalues_2x2(A)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        values = []
        for value, mult in A.eigenvals().items():
            values.extend([value] * int(mult))
        values = sorted(values, key=lambda v: float(v))
        return sympy.ImmutableMatrix(len(values), 1, values)
