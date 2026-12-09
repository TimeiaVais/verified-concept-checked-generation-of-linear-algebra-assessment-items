import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


def _term(coef, var, first):
    c = int(coef)
    if c == 0:
        return ""
    sign = "-" if c < 0 else "+"
    mag = abs(c)
    body = var if mag == 1 else str(mag) + var
    if first:
        return ("-" if c < 0 else "") + body
    return " " + sign + " " + body


def _expr(a, b):
    s = _term(a, "x", True)
    first = s == ""
    s += _term(b, "y", first)
    return s if s else "0"


class CramerRule2x2Family:
    name = "cramer_rule_2x2_nonsingular"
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
                "degenerate_parameters", "The matrix A is singular."
            )
        if b[0, 0] == 0 and b[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Zero right-hand side: the answer is trivial and does not depend on det A.",
            )
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eq1 = _expr(A[0, 0], A[0, 1]) + " = " + str(int(b[0, 0]))
        eq2 = _expr(A[1, 0], A[1, 1]) + " = " + str(int(b[1, 0]))
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + eq1 + "; " + eq2 + "."
        return "Solve the system by Cramer's rule: " + eq1 + "; " + eq2 + "."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A.det()
        x = sympy.Matrix([[b[0, 0], A[0, 1]], [b[1, 0], A[1, 1]]]).det() / d
        y = sympy.Matrix([[A[0, 0], b[0, 0]], [A[1, 0], b[1, 0]]]).det() / d
        return sympy.ImmutableMatrix(2, 1, [sympy.nsimplify(x), sympy.nsimplify(y)])
