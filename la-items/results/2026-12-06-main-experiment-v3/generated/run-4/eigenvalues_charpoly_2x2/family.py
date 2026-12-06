import random

import sympy
from la_items import contracts
from la_items.steplib import eigenvalues


class EigenvaluesCharPoly2x2:
    name = "eigenvalues_charpoly_2x2"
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

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Eigenvalues are repeated or not real.",
            )
        root = sympy.sqrt(disc)
        if not root.is_integer:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Discriminant is not a perfect square.",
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

    def solve(self, parameters) -> sympy.Basic:
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = parameters["A"]
        values = []
        for value, mult in A.eigenvals().items():
            values.extend([value] * mult)
        values.sort(key=lambda v: float(v))
        return sympy.ImmutableMatrix(2, 1, values)
