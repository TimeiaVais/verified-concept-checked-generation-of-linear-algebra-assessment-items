import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class CramerRule2x2Family:
    name = "cramer_rule_2x2_system"
    target_concepts = contracts.ConceptVector(
        frozenset({"cramer_rule", "det_2x2", "singularity"})
    )
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The coefficient matrix is singular."
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Zero right-hand side: the answer does not depend on det A.",
            )
        return None

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    @staticmethod
    def _term(c, name, first):
        if c == 0:
            return ""
        sign = "-" if c < 0 else "+"
        mag = abs(c)
        coef = "" if mag == 1 else str(mag)
        if first:
            return ("-" if c < 0 else "") + coef + name
        return " " + sign + " " + coef + name

    def _equation(self, a, c, r):
        s = ""
        first = True
        for coef, nm in ((a, "x"), (c, "y")):
            t = self._term(coef, nm, first)
            if t:
                s += t
                first = False
        if first:
            s = "0"
        return s + " = " + str(r)

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eqs = "; ".join(
            self._equation(A[i, 0], A[i, 1], b[i, 0]) for i in range(2)
        )
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + eqs + "."
        return "Solve the system by Cramer's rule: " + eqs + "."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        dx = b[0, 0] * A[1, 1] - A[0, 1] * b[1, 0]
        dy = A[0, 0] * b[1, 0] - b[0, 0] * A[1, 0]
        return sympy.ImmutableMatrix(
            2, 1, [sympy.Rational(dx, d), sympy.Rational(dy, d)]
        )
