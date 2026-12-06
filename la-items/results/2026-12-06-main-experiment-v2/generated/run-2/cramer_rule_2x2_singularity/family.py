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

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            x = [rng.randint(-5, 5), rng.randint(-5, 5)]
            raw = [A[0, 0] * x[0] + A[0, 1] * x[1],
                   A[1, 0] * x[0] + A[1, 1] * x[1]]
            if any(abs(v) > 5 for v in raw) and False:
                continue
            b = sympy.ImmutableMatrix(2, 1, raw)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "The coefficient matrix is singular, Cramer's rule does not apply.",
            )
        if all(v == 0 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Zero right-hand side: the answer is zero regardless of the determinant check.",
            )
        return None

    @staticmethod
    def _equation(c1, c2, rhs):
        parts = ""
        first = True
        for c, var in ((c1, "x"), (c2, "y")):
            c = int(c)
            if c == 0:
                continue
            mag = abs(c)
            body = var if mag == 1 else f"{mag}{var}"
            if first:
                parts = ("-" if c < 0 else "") + body
                first = False
            else:
                parts += (" - " if c < 0 else " + ") + body
        return f"{parts} = {int(rhs)}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему за формулами Крамера: {e1}; {e2}."
        return f"Solve the system by Cramer's rule: {e1}; {e2}."

    def solve(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        linear_systems.check_nonsingular(A)
        return linear_systems.cramer_rule_2x2(A, b)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
