import random
from typing import Any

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
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters) -> contracts.ParameterProblem | None:
        A = parameters["A"]
        b = parameters["b"]
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero coefficient would change the equation format",
            )
        if A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0] == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "the coefficient matrix is singular"
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero right-hand side makes the answer independent of the determinant",
            )
        return None

    @staticmethod
    def _equation(a, c, d) -> str:
        def lead(k, var):
            if k == 1:
                return var
            if k == -1:
                return "-" + var
            return f"{k}{var}"

        def follow(k, var):
            sign = " + " if k > 0 else " - "
            m = abs(k)
            return sign + (var if m == 1 else f"{m}{var}")

        return lead(a[0], "x") + follow(a[1], "y") + f" = {d}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation((int(A[0, 0]), int(A[0, 1])), None, int(b[0, 0]))
        e2 = self._equation((int(A[1, 0]), int(A[1, 1])), None, int(b[1, 0]))
        system = f"{e1}; {e2}."
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + system
        return "Solve the system by Cramer's rule: " + system

    def solve(self, parameters) -> sympy.Basic:
        A = parameters["A"]
        b = parameters["b"]
        linear_systems.check_nonsingular(A)
        return linear_systems.cramer_rule_2x2(A, b)

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = parameters["A"]
        b = parameters["b"]
        return sympy.ImmutableMatrix(A.inv() * b)
