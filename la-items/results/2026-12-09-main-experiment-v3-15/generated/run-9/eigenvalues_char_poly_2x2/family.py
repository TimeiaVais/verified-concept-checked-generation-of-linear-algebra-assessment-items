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

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            entries = [sympy.Integer(rng.randint(-5, 5)) for _ in range(4)]
            parameters = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.shape != (2, 2):
            return contracts.ParameterProblem(
                "degenerate_parameters", "A must be 2x2."
            )
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        if any(abs(x) > 5 for x in (a, b, c, d)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Entries must be within -5..5."
            )
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Eigenvalues must be real and distinct.",
            )
        root = sympy.integer_nthroot(int(disc), 2)
        if not root[1]:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues should be integers.",
            )
        return None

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
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        lam = sympy.Symbol("lam")
        poly = (A - lam * sympy.eye(2)).det()
        roots = sympy.roots(sympy.Poly(poly, lam))
        values = []
        for r, mult in roots.items():
            values.extend([r] * int(mult))
        values = sorted(values, key=lambda v: float(v))
        return sympy.ImmutableMatrix(2, 1, values)
