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

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            nonzero = [v for v in range(-5, 6) if v != 0]
            A = sympy.ImmutableMatrix(
                2, 2, [sympy.Integer(rng.choice(nonzero)) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(
                2, 1, [sympy.Integer(rng.choice(nonzero)) for _ in range(2)]
            )
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Wrong parameter shapes."
            )
        if A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "The coefficient matrix is singular; Cramer's rule does not apply.",
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Zero constants make the determinants A_j irrelevant to the answer.",
            )
        return None

    @staticmethod
    def _term(c, var, first):
        c = int(c)
        mag = abs(c)
        body = var if mag == 1 else f"{mag}{var}"
        if first:
            return ("-" if c < 0 else "") + body
        return (" - " if c < 0 else " + ") + body

    def _equation(self, row, const):
        left = self._term(row[0], "x", True) + self._term(row[1], "y", False)
        return f"{left} = {int(const)}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        eq1 = self._equation([A[0, 0], A[0, 1]], b[0, 0])
        eq2 = self._equation([A[1, 0], A[1, 1]], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {eq1}; {eq2}."
        return f"Solve the system by Cramer's rule: {eq1}; {eq2}."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        sol = A.inv() * b
        return sympy.ImmutableMatrix(sol.applyfunc(sympy.nsimplify))
