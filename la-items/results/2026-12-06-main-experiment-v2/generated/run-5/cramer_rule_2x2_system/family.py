import random
from typing import Any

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
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters: Any):
        A = parameters["A"]
        b = parameters["b"]
        if any(entry == 0 for entry in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient in the system"
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "the coefficient matrix is singular"
            )
        if all(entry == 0 for entry in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero right-hand side: the answer is zero regardless of the determinants",
            )
        return None

    @staticmethod
    def _term(coef: int, var: str, first: bool) -> str:
        c = int(coef)
        mag = abs(c)
        body = var if mag == 1 else f"{mag}{var}"
        if first:
            return f"-{body}" if c < 0 else body
        return f" - {body}" if c < 0 else f" + {body}"

    def _equation(self, a: Any, c: Any, rhs: Any) -> str:
        return f"{self._term(a, 'x', True)}{self._term(c, 'y', False)} = {int(rhs)}"

    def render_question(self, parameters: Any, language: str) -> str:
        A = parameters["A"]
        b = parameters["b"]
        eq1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        eq2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {eq1}; {eq2}."
        return f"Solve the system by Cramer's rule: {eq1}; {eq2}."

    def solve(self, parameters: Any) -> sympy.Basic:
        A = parameters["A"]
        b = parameters["b"]
        linear_systems.check_nonsingular(A)
        return linear_systems.cramer_rule_2x2(A, b)

    def compute_reference_answer(self, parameters: Any) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        d = A.det()
        A1 = A.copy()
        A1[:, 0] = b
        A2 = A.copy()
        A2[:, 1] = b
        return sympy.ImmutableMatrix([[A1.det() / d], [A2.det() / d]])
