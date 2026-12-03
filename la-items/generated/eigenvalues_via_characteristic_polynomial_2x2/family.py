import random

import sympy
from la_items import contracts
from la_items.steplib import eigenvalues
from la_items.steplib import determinants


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

    def sample_parameters(self, seed: int) -> dict:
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
                    "degenerate_parameters", "entry out of range"
                )
        disc = (a + d) ** 2 - 4 * (a * d - b * c)
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "eigenvalues are not two distinct real numbers"
            )
        if not sympy.sqrt(disc).is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        text = "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])
        if language == "uk":
            return (
                "Знайдіть власні значення матриці A за допомогою характеристичного "
                "многочлена, A = " + text + ". Запишіть їх у порядку зростання."
            )
        return (
            "Find the eigenvalues of A using the characteristic polynomial, A = "
            + text
            + ". List them in increasing order."
        )

    def solve(self, parameters):
        A = parameters["A"]
        shifted = eigenvalues.subtract_lambda_identity(A)
        determinants.det_2x2(shifted)
        eigenvalues.characteristic_polynomial_2x2(A)
        return eigenvalues.eigenvalues_2x2(A)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        lam = sympy.Symbol("lam")
        poly = (A - lam * sympy.eye(2)).det()
        roots = sorted(sympy.solve(sympy.Eq(poly, 0), lam))
        return sympy.Matrix([[roots[0]], [roots[1]]])
