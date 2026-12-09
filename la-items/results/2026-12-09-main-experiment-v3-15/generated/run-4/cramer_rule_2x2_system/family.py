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

    def sample_parameters(self, seed):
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
        det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        if det == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "The matrix is singular."
            )
        for i in range(2):
            if A[i, 0] == 0 and A[i, 1] == 0:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "A row of A is zero."
                )
        if b[0, 0] == 0 and b[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "Zero right-hand side."
            )
        x = (b[0, 0] * A[1, 1] - A[0, 1] * b[1, 0]) / det
        y = (A[0, 0] * b[1, 0] - b[0, 0] * A[1, 0]) / det
        if x == 0 and y == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "Trivial solution."
            )
        if not (x.is_integer and y.is_integer):
            return contracts.ParameterProblem(
                "degenerate_parameters", "Solution is not an integer."
            )
        return None

    def _equation(self, a, c, rhs):
        parts = []
        for coef, var in ((a, "x"), (c, "y")):
            if coef == 0:
                continue
            if coef == 1:
                term = var
                sign = "+"
            elif coef == -1:
                term = var
                sign = "-"
            else:
                term = str(abs(coef)) + var
                sign = "+" if coef > 0 else "-"
            if not parts:
                parts.append(("-" if sign == "-" else "") + term)
            else:
                parts.append(" " + sign + " " + term)
        return "".join(parts) + " = " + str(rhs)

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + e1 + "; " + e2 + "."
        return "Solve the system by Cramer's rule: " + e1 + "; " + e2 + "."

    def solve(self, parameters):
        linear_systems.check_nonsingular(parameters["A"])
        return linear_systems.cramer_rule_2x2(parameters["A"], parameters["b"])

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        return sympy.ImmutableMatrix(A.LUsolve(b))
