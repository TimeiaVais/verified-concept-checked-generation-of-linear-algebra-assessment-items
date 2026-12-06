import random
import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSystem2x2:
    name = "gauss_system_2x2"
    target_concepts = contracts.ConceptVector(frozenset({
        "back_substitution",
        "elementary_row_ops",
        "gauss_forward",
        "slae_matrix_form",
    }))
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            entries = [rng.choice([v for v in range(-5, 6) if v != 0]) for _ in range(4)]
            sol = [rng.randint(-5, 5) for _ in range(2)]
            A = sympy.ImmutableMatrix(2, 2, entries)
            x = sympy.ImmutableMatrix(2, 1, sol)
            b = sympy.ImmutableMatrix(A * x)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong parameter shapes")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "coefficient matrix is singular")
        if any(abs(v) > 5 or v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "coefficients out of range or zero")
        if any(abs(v) > 5 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters", "constants out of range")
        return None

    @staticmethod
    def _equation(a, c, d):
        def term(coef, var, first):
            coef = int(coef)
            mag = abs(coef)
            body = var if mag == 1 else str(mag) + var
            if first:
                return ("-" if coef < 0 else "") + body
            return (" - " if coef < 0 else " + ") + body
        return term(a, "x", True) + term(c, "y", False) + " = " + str(int(d))

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eq1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        eq2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему методом Гаусса: " + eq1 + "; " + eq2 + "."
        return "Solve the system by Gaussian elimination: " + eq1 + "; " + eq2 + "."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.LUsolve(b))
