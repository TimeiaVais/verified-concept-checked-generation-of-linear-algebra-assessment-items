import random

import sympy

from la_items import contracts
from la_items.steplib import eigenvalues


class EigenvaluesCharPoly2x2:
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
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "eigenvalues must be real and distinct",
            )
        root = sympy.sqrt(disc)
        if not root.is_Integer:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "discriminant must be a perfect square",
            )
        if b == 0 and c == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "matrix is diagonal, characteristic polynomial is trivial",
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
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        values = []
        for val, mult in A.eigenvals().items():
            values.extend([sympy.nsimplify(val)] * mult)
        values.sort()
        return sympy.ImmutableMatrix(len(values), 1, values)
