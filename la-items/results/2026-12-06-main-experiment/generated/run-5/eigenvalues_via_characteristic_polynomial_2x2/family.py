import random
from typing import Any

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

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            parameters = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters) -> "contracts.ParameterProblem | None":
        matrix = parameters["A"]
        a, b, c, d = matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]
        if any(abs(x) > 5 for x in (a, b, c, d)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "entries out of range"
            )
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "eigenvalues are not two distinct real numbers"
            )
        root = sympy.sqrt(disc)
        if not root.is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        return None

    def render_question(self, parameters, language) -> str:
        matrix = parameters["A"]
        text = "[[{}, {}], [{}, {}]]".format(
            matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]
        )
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

    def solve(self, parameters) -> sympy.Basic:
        matrix = parameters["A"]
        shifted = eigenvalues.subtract_lambda_identity(matrix)
        poly = eigenvalues.characteristic_polynomial_2x2(matrix)
        det_value = determinants.det_2x2(matrix)
        result = eigenvalues.eigenvalues_2x2(matrix)
        return result

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        matrix = sympy.Matrix(parameters["A"])
        lam = sympy.Symbol("lam")
        poly = (matrix - lam * sympy.eye(2)).det()
        roots = sorted(sympy.roots(sympy.Poly(poly, lam), multiple=True))
        return sympy.ImmutableMatrix(len(roots), 1, roots)
