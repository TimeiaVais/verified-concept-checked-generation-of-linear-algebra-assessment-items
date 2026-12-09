import random
from typing import Any

import sympy
from la_items import contracts
from la_items.steplib import eigenvalues
from la_items.steplib import determinants


class EigenvaluesViaCharPoly2x2:
    name = "eigenvalues_via_characteristic_polynomial_2x2"
    target_concepts = contracts.ConceptVector(
        frozenset({"characteristic_polynomial", "det_2x2", "eigenvalue", "matrix_linear_ops"})
    )
    parameter_shapes = {"A": (2, 2)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            params = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        a, b, c, d = A[0, 0], A[0, 1], A[1, 0], A[1, 1]
        if b == 0 and c == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Diagonal matrix: the characteristic polynomial is trivial.",
            )
        disc = (a - d) ** 2 + 4 * b * c
        if disc <= 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues must be real and distinct.",
            )
        if not sympy.sqrt(disc).is_Integer:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Eigenvalues are not integers, so the answer would be hard to state exactly.",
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
            + text + ". List them in increasing order."
        )

    def solve(self, parameters):
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        lam = sympy.Symbol("lam")
        poly = (A - lam * sympy.eye(2)).det()
        rts = sympy.roots(sympy.Poly(sympy.expand(poly), lam))
        values = []
        for r, mult in rts.items():
            values.extend([r] * int(mult))
        values.sort()
        return sympy.ImmutableMatrix(len(values), 1, values)
