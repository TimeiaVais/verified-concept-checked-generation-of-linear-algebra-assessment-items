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
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient"
            )
        if A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "singular coefficient matrix"
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero constants give the zero solution regardless of det A",
            )
        return None

    @staticmethod
    def _term(coef, var, first):
        c = int(coef)
        sign = "-" if c < 0 else "+"
        mag = abs(c)
        body = var if mag == 1 else f"{mag}{var}"
        if first:
            return ("-" if c < 0 else "") + body
        return f" {sign} {body}"

    def _equation(self, row, const):
        left = self._term(row[0], "x", True) + self._term(row[1], "y", False)
        return f"{left} = {int(const)}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation([A[0, 0], A[0, 1]], b[0, 0])
        e2 = self._equation([A[1, 0], A[1, 1]], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {e1}; {e2}."
        return f"Solve the system by Cramer's rule: {e1}; {e2}."

    def solve(self, parameters) -> sympy.Basic:
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
