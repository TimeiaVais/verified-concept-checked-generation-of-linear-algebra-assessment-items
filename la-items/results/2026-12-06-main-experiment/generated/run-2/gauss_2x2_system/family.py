import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSystem2x2:
    name = "gauss_2x2_system"
    target_concepts = contracts.ConceptVector(frozenset({
        "back_substitution",
        "elementary_row_ops",
        "gauss_forward",
        "slae_matrix_form",
    }))
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            a = [rng.randint(-5, 5) for _ in range(4)]
            b = [rng.randint(-5, 5) for _ in range(2)]
            params = {
                "A": sympy.ImmutableMatrix(2, 2, a),
                "b": sympy.ImmutableMatrix(2, 1, b),
            }
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if any(A[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "singular coefficient matrix")
        if A[0, 0] + A[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "row operation gives zero pivot")
        sol = A.inv() * b
        if not all(v.is_integer for v in sol):
            return contracts.ParameterProblem(
                "degenerate_parameters", "non-integer solution")
        return None

    @staticmethod
    def _equation(c1, c2, rhs):
        def term(c, var, first):
            sign = "-" if c < 0 else "+"
            mag = abs(c)
            body = var if mag == 1 else str(mag) + var
            if first:
                return ("-" if c < 0 else "") + body
            return " " + sign + " " + body
        return term(int(c1), "x", True) + term(int(c2), "y", False) + " = " + str(int(rhs))

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему методом Гаусса: " + e1 + "; " + e2 + "."
        return "Solve the system by Gaussian elimination: " + e1 + "; " + e2 + "."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        aug = linear_systems.add_row_multiple(aug, 0, 1, 1)
        echelon = linear_systems.forward_elimination_2x2(aug)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
