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
            nonzero = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
            A = sympy.ImmutableMatrix(
                2, 2, [rng.choice(nonzero) for _ in range(4)])
            sol = sympy.Matrix([rng.randint(-5, 5), rng.randint(-5, 5)])
            b = sympy.ImmutableMatrix(A * sol)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong shapes")
        if any(v == 0 or abs(v) > 5 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "coefficients must be nonzero and within range")
        if any(abs(v) > 5 for v in b):
            return contracts.ParameterProblem(
                "degenerate_parameters", "constants out of range")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "singular coefficient matrix")
        x = A.inv() * b
        if any(not v.is_integer for v in x):
            return contracts.ParameterProblem(
                "degenerate_parameters", "solution is not integer")
        return None

    @staticmethod
    def _equation(a, c, rhs):
        def coef(v):
            if v == 1:
                return ""
            if v == -1:
                return "-"
            return str(v)
        first = coef(a) + "x"
        sign = " + " if c > 0 else " - "
        mag = abs(c)
        second = ("" if mag == 1 else str(mag)) + "y"
        return f"{first}{sign}{second} = {rhs}"

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(int(A[0, 0]), int(A[0, 1]), int(b[0, 0]))
        e2 = self._equation(int(A[1, 0]), int(A[1, 1]), int(b[1, 0]))
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {e1}; {e2}."
        return f"Solve the system by Gaussian elimination: {e1}; {e2}."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
