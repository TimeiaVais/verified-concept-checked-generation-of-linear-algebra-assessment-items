import random
import sympy
from la_items import contracts
from la_items.steplib import linear_systems


def _term(c, var, first):
    if c == 0:
        return ""
    sign = "-" if c < 0 else "+"
    a = abs(c)
    body = var if a == 1 else f"{a}{var}"
    if first:
        return ("-" if c < 0 else "") + body
    return f" {sign} {body}"


def _eq(a, b, c):
    s = _term(a, "x", True)
    first = s == ""
    s += _term(b, "y", first)
    return f"{s} = {c}"


class CramerRule2x2Family:
    name = "cramer_rule_2x2_system"
    target_concepts = contracts.ConceptVector(
        frozenset({"cramer_rule", "det_2x2", "singularity"})
    )
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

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

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        if d == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The coefficient matrix is singular."
            )
        if b[0, 0] == 0 and b[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "Zero right-hand side gives a trivial answer."
            )
        dx = b[0, 0] * A[1, 1] - A[0, 1] * b[1, 0]
        dy = A[0, 0] * b[1, 0] - b[0, 0] * A[1, 0]
        if dx == 0 or dy == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A zero coordinate would not depend on the determinant.",
            )
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        e1 = _eq(A[0, 0], A[0, 1], b[0, 0])
        e2 = _eq(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {e1}; {e2}."
        return f"Solve the system by Cramer's rule: {e1}; {e2}."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        return sympy.ImmutableMatrix(A.LUsolve(b))
