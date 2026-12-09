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
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The coefficient matrix is singular."
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Zero right-hand side gives the zero solution regardless of det A.",
            )
        return None

    def sample_parameters(self, seed: int) -> dict:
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
    def _equation(a, c, rhs):
        text = ""
        for coef, var in ((a[0], "x"), (a[1], "y")):
            coef = int(coef)
            if coef == 0:
                continue
            mag = abs(coef)
            body = var if mag == 1 else f"{mag}{var}"
            if text == "":
                text = ("-" if coef < 0 else "") + body
            else:
                text += (" - " if coef < 0 else " + ") + body
        if text == "":
            text = "0"
        return f"{text} = {int(rhs)}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        eqs = "; ".join(
            self._equation([A[i, 0], A[i, 1]], None, b[i, 0]) for i in range(2)
        )
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {eqs}."
        return f"Solve the system by Cramer's rule: {eqs}."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
