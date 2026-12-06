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

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            params = {
                "A": sympy.ImmutableMatrix(2, 2, entries),
            }
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.shape != (2, 2):
            return contracts.ParameterProblem(
                "degenerate_parameters", "matrix must be 2x2"
            )
        for v in A:
            if not (-5 <= v <= 5):
                return contracts.ParameterProblem(
                    "degenerate_parameters", "entry out of range"
                )
        trace = A[0, 0] + A[1, 1]
        det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        disc = trace * trace - 4 * det
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "eigenvalues are not two distinct real numbers",
            )
        root = sympy.sqrt(disc)
        if not root.is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        if (trace + root) % 2 != 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        return None

    def render_question(self, parameters, language) -> str:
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
        determinants.det_2x2(shifted)
        eigenvalues.characteristic_polynomial_2x2(A)
        return eigenvalues.eigenvalues_2x2(A)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        lam = sympy.Symbol("lam")
        poly = (A - lam * sympy.eye(2)).det()
        roots = sorted(sympy.solve(sympy.expand(poly), lam))
        return sympy.ImmutableMatrix(len(roots), 1, roots)
