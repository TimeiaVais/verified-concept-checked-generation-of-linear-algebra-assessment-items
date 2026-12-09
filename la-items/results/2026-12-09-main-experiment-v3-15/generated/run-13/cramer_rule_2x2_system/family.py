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
        det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        if det == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "the coefficient matrix is singular"
            )
        if all(b[i, 0] == 0 for i in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero constants: the solution is zero regardless of det A",
            )
        if all(A[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero matrix"
            )
        sol = A.inv() * b
        if any(not v.is_integer for v in sol):
            return contracts.ParameterProblem(
                "degenerate_parameters", "non-integer solution"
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
    def _equation(c1, c2, rhs):
        def term(c, v, first):
            if c == 0:
                return ""
            sign = "-" if c < 0 else "+"
            mag = abs(c)
            body = v if mag == 1 else f"{mag}{v}"
            if first:
                return ("-" if c < 0 else "") + body
            return f" {sign} {body}"

        s = term(c1, "x", True)
        s += term(c2, "y", s == "")
        return f"{s} = {rhs}"

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {e1}; {e2}."
        return f"Solve the system by Cramer's rule: {e1}; {e2}."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A.det()
        A1 = sympy.Matrix(A)
        A1[:, 0] = b
        A2 = sympy.Matrix(A)
        A2[:, 1] = b
        return sympy.ImmutableMatrix([[A1.det() / d], [A2.det() / d]])
