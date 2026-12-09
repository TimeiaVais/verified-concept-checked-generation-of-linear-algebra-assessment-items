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

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if any(A[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "singular matrix")
        if all(b[i, 0] == 0 for i in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero constants: answer does not depend on det A")
        if any(abs(b[i, 0]) > 5 for i in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "constants out of range")
        return None

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)])
            x = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)])
            b = sympy.ImmutableMatrix(A * x)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    @staticmethod
    def _term(coef, var, first):
        c = int(coef)
        mag = abs(c)
        body = var if mag == 1 else str(mag) + var
        if first:
            return ("-" if c < 0 else "") + body
        return (" - " if c < 0 else " + ") + body

    def _equation(self, a, b, c):
        return (self._term(a, "x", True) + self._term(b, "y", False)
                + " = " + str(int(c)))

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eqs = "; ".join(
            self._equation(A[i, 0], A[i, 1], b[i, 0]) for i in range(2)
        )
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + eqs + "."
        return "Solve the system by Cramer's rule: " + eqs + "."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        d = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        dx = b[0, 0] * A[1, 1] - A[0, 1] * b[1, 0]
        dy = A[0, 0] * b[1, 0] - b[0, 0] * A[1, 0]
        return sympy.ImmutableMatrix(2, 1, [sympy.Rational(dx, d),
                                            sympy.Rational(dy, d)])
