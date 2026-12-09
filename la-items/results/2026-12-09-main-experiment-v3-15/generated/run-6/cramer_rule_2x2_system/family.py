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
        det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        if det == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The coefficient matrix is singular."
            )
        if b[0, 0] == 0 and b[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Zero right-hand side: the answer does not depend on det A.",
            )
        return None

    @staticmethod
    def _term(coef, var, first):
        c = int(coef)
        if c == 0:
            return ""
        sign = "-" if c < 0 else "+"
        mag = abs(c)
        body = ("" if mag == 1 else str(mag)) + var
        if first:
            return ("-" if c < 0 else "") + body
        return " " + sign + " " + body

    def _equation(self, row, const):
        s = self._term(row[0], "x", True)
        s += self._term(row[1], "y", s == "")
        if s == "":
            s = "0"
        return s + " = " + str(int(const))

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation([A[0, 0], A[0, 1]], b[0, 0])
        e2 = self._equation([A[1, 0], A[1, 1]], b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + e1 + "; " + e2 + "."
        return "Solve the system by Cramer's rule: " + e1 + "; " + e2 + "."

    def solve(self, parameters) -> sympy.Basic:
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = parameters["A"]
        b = parameters["b"]
        sol = A.LUsolve(b)
        return sympy.ImmutableMatrix(2, 1, [sympy.nsimplify(sol[0, 0]), sympy.nsimplify(sol[1, 0])])
