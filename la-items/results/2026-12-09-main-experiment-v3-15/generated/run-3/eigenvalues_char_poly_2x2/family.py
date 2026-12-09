import random

import sympy
from la_items import contracts
from la_items.steplib import eigenvalues


class EigenvaluesViaCharPoly2x2:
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
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            params = {"A": A}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        disc = (a + d) ** 2 - 4 * (a * d - b * c)
        if disc == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "repeated eigenvalue; the discriminant is zero",
            )
        if disc < 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not real"
            )
        root = sympy.sqrt(disc)
        if not root.is_integer:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        if (a + d + root) % 2 != 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "eigenvalues are not integers"
            )
        return None

    def _matrix_text(self, A):
        return "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])

    def render_question(self, parameters, language) -> str:
        m = self._matrix_text(parameters["A"])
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
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        lam = sympy.Symbol("lam")
        poly = (A - lam * sympy.eye(2)).det()
        rts = sympy.roots(sympy.Poly(poly, lam))
        vals = []
        for r, mult in rts.items():
            vals.extend([r] * int(mult))
        vals.sort()
        return sympy.ImmutableMatrix(len(vals), 1, vals)
