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

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            A = sympy.ImmutableMatrix(2, 2, entries)
            params = {"A": A}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        disc = (a - d) ** 2 + 4 * b * c
        if disc < 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "complex eigenvalues"
            )
        if disc == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "repeated eigenvalue"
            )
        r = sympy.integer_nthroot(int(disc), 2)
        if not r[1]:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not rational"
            )
        if (a + d + r[0]) % 2 != 0:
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

    def solve(self, parameters) -> sympy.Basic:
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        M = sympy.Matrix(parameters["A"])
        vals = []
        for value, mult in M.eigenvals().items():
            vals.extend([value] * mult)
        vals = sorted(vals)
        return sympy.ImmutableMatrix(len(vals), 1, vals)
