import random

import sympy

from la_items import contracts
from la_items.steplib import linear_systems


def _side(row):
    text = ""
    for i, var in enumerate(("x", "y")):
        k = int(row[i])
        if k == 0:
            continue
        mag = abs(k)
        body = (var if mag == 1 else str(mag) + var)
        if not text:
            text = ("-" if k < 0 else "") + body
        else:
            text += (" - " if k < 0 else " + ") + body
    return text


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
                "degenerate_parameters",
                "A coefficient is zero; the standard equation form needs all terms.",
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "The constants are all zero; the solution is trivial.",
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "The coefficient matrix is singular; Cramer's rule does not apply.",
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        eqs = "; ".join(
            _side([A[i, 0], A[i, 1]]) + " = " + str(int(b[i, 0]))
            for i in range(2)
        )
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + eqs + "."
        return "Solve the system by Cramer's rule: " + eqs + "."

    def solve(self, parameters) -> sympy.Basic:
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
