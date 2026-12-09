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
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            parameters = {"A": A, "b": b}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The coefficient matrix is singular."
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Zero constants: the answer is zero whatever det A is.",
            )
        return None

    @staticmethod
    def _equation(c1, c2, rhs) -> str:
        c1 = int(c1)
        c2 = int(c2)
        parts = ""
        if c1 != 0:
            if c1 == 1:
                parts = "x"
            elif c1 == -1:
                parts = "-x"
            else:
                parts = f"{c1}x"
        if c2 != 0:
            mag = abs(c2)
            term = "y" if mag == 1 else f"{mag}y"
            if parts:
                parts += (" + " if c2 > 0 else " - ") + term
            else:
                parts = term if c2 > 0 else "-" + term
        return f"{parts} = {int(rhs)}"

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
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
