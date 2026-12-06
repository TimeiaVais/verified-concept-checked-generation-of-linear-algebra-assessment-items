import random

import sympy
from la_items import contracts
from la_items.steplib import determinants, eigenvalues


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

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues are not two distinct real numbers.",
            )
        root = sympy.integer_nthroot(int(disc), 2)
        if not root[1]:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues are not rational.",
            )
        if (a + d + root[0]) % 2 != 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues are not integers.",
            )
        return None

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            parameters = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def render_question(self, parameters, language):
        A = parameters["A"]
        text = "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])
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
        poly_by_det = determinants.det_2x2(shifted)
        poly = eigenvalues.characteristic_polynomial_2x2(A)
        result = eigenvalues.eigenvalues_2x2(A)
        return result

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        values = []
        for value, mult in sympy.Matrix(A).eigenvals().items():
            values.extend([value] * mult)
        values = sorted(values, key=lambda v: float(v))
        return sympy.ImmutableMatrix(2, 1, values)
