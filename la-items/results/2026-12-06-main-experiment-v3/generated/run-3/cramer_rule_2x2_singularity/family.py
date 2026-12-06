import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class CramerRule2x2Family:
    name = "cramer_rule_2x2_singularity"
    target_concepts = contracts.ConceptVector(
        frozenset({"cramer_rule", "det_2x2", "singularity"})
    )
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)]
            )
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        if d == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The coefficient matrix is singular."
            )
        # every coefficient must appear in the rendered text (nonzero entries
        # needed for the sentence form with natural terms)
        for i in range(2):
            for j in range(2):
                if A[i, j] == 0:
                    return contracts.ParameterProblem(
                        "degenerate_parameters",
                        "Zero coefficient makes the equation form irregular.",
                    )
        sol = [
            sympy.Rational(
                b[0, 0] * A[1, 1] - A[0, 1] * b[1, 0], d
            ),
            sympy.Rational(
                A[0, 0] * b[1, 0] - b[0, 0] * A[1, 0], d
            ),
        ]
        if sol[0] == 0 and sol[1] == 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Zero solution: determinants of A_j would not affect the answer.",
            )
        return None

    @staticmethod
    def _term(coef, var, first):
        c = int(coef)
        sign_neg = c < 0
        mag = abs(c)
        body = var if mag == 1 else f"{mag}{var}"
        if first:
            return ("-" if sign_neg else "") + body
        return (" - " if sign_neg else " + ") + body

    def _equation(self, a, b, c):
        return (
            self._term(a, "x", True)
            + self._term(b, "y", False)
            + " = "
            + str(int(c))
        )

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {e1}; {e2}."
        return f"Solve the system by Cramer's rule: {e1}; {e2}."

    def solve(self, parameters) -> sympy.Basic:
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        d = A.det()
        A1 = A.copy()
        A1[0, 0] = b[0, 0]
        A1[1, 0] = b[1, 0]
        A2 = A.copy()
        A2[0, 1] = b[0, 0]
        A2[1, 1] = b[1, 0]
        return sympy.ImmutableMatrix(
            2, 1, [sympy.nsimplify(A1.det() / d), sympy.nsimplify(A2.det() / d)]
        )
