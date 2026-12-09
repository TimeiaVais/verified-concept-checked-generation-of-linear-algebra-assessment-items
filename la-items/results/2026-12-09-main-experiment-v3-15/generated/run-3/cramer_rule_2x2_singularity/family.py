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

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            x = sympy.ImmutableMatrix([rng.randint(-5, 5) for _ in range(2)])
            b = sympy.ImmutableMatrix(A * x)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "det A is zero"
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero right-hand side: singularity does not affect the answer",
            )
        if any(abs(v) > 5 for v in b) or any(abs(v) > 5 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "entries out of range"
            )
        sol = A.LUsolve(b)
        if any(not v.is_integer for v in sol):
            return contracts.ParameterProblem(
                "degenerate_parameters", "non-integer solution"
            )
        return None

    @staticmethod
    def _eq(a, c, d):
        parts = []
        for coef, var in ((a, "x"), (c, "y")):
            if coef == 0:
                continue
            mag = "" if abs(coef) == 1 else str(abs(coef))
            term = mag + var
            if not parts:
                parts.append(("-" if coef < 0 else "") + term)
            else:
                parts.append((" - " if coef < 0 else " + ") + term)
        return "".join(parts) + " = " + str(d)

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eqs = "; ".join(
            self._eq(int(A[i, 0]), int(A[i, 1]), int(b[i, 0])) for i in range(2)
        )
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + eqs + "."
        return "Solve the system by Cramer's rule: " + eqs + "."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A.det()
        x = sympy.Matrix(A)
        x1 = x.copy()
        x1[:, 0] = b
        x2 = x.copy()
        x2[:, 1] = b
        return sympy.ImmutableMatrix([x1.det() / d, x2.det() / d])
