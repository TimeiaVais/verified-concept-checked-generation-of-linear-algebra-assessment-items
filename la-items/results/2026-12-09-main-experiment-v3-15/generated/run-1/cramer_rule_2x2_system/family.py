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
            A = sympy.ImmutableMatrix(
                2, 2, [sympy.Integer(rng.randint(-5, 5)) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(
                2, 1, [sympy.Integer(rng.randint(-5, 5)) for _ in range(2)]
            )
            parameters = {"A": A, "b": b}
            if self.find_parameter_problem(parameters) is None:
                return parameters

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if any(A[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient in the system"
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "the coefficient matrix is singular"
            )
        if b[0, 0] == 0 and b[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero right-hand side gives a trivial answer"
            )
        return None

    @staticmethod
    def _term(coef, var, first):
        c = int(coef)
        mag = "" if abs(c) == 1 else str(abs(c))
        if first:
            sign = "-" if c < 0 else ""
            return sign + mag + var
        sign = " - " if c < 0 else " + "
        return sign + mag + var

    def _equation(self, a, c, rhs):
        return self._term(a, "x", True) + self._term(c, "y", False) + " = " + str(int(rhs))

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        eq1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        eq2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + eq1 + "; " + eq2 + "."
        return "Solve the system by Cramer's rule: " + eq1 + "; " + eq2 + "."

    def solve(self, parameters):
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        d = A.det()
        d1 = sympy.Matrix([[b[0, 0], A[0, 1]], [b[1, 0], A[1, 1]]]).det()
        d2 = sympy.Matrix([[A[0, 0], b[0, 0]], [A[1, 0], b[1, 0]]]).det()
        return sympy.ImmutableMatrix(2, 1, [sympy.nsimplify(d1 / d), sympy.nsimplify(d2 / d)])
