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
            parameters = {"A": A, "b": b}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        if d == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "det A is zero, Cramer's rule does not apply."
            )
        # every coefficient must be nonzero-free of trivial rows/columns
        for i in range(2):
            if A[i, 0] == 0 and A[i, 1] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "A row of A is zero."
                )
        # each equation must show both unknowns' terms sensibly (allowed zeros),
        # but solution should depend on the determinants: require b nonzero
        if b[0, 0] == 0 and b[1, 0] == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "Zero right-hand side gives trivial solution."
            )
        return None

    @staticmethod
    def _term(coef, var, first):
        if coef == 0:
            return ""
        sign = "-" if coef < 0 else "+"
        mag = abs(coef)
        body = var if mag == 1 else f"{mag}{var}"
        if first:
            return ("-" if coef < 0 else "") + body
        return f" {sign} {body}"

    def _equation(self, a, c, rhs):
        left = self._term(a, "x", True)
        first = left == ""
        left += self._term(c, "y", first)
        if left == "":
            left = "0"
        return f"{left} = {rhs}"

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
        A = parameters["A"]
        b = parameters["b"]
        d = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        dx = b[0, 0] * A[1, 1] - A[0, 1] * b[1, 0]
        dy = A[0, 0] * b[1, 0] - b[0, 0] * A[1, 0]
        return sympy.ImmutableMatrix(
            2, 1, [sympy.Rational(dx, d), sympy.Rational(dy, d)]
        )
