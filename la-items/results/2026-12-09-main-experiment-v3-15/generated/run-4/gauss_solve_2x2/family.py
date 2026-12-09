import random
import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSolve2x2:
    name = "gauss_solve_2x2"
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
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)])
            b = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A coefficient is zero; the equation cannot be rendered in the fixed form.")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "The coefficient matrix is singular.")
        return None

    @staticmethod
    def _coef(c, var, first):
        c = int(c)
        mag = "" if abs(c) == 1 else str(abs(c))
        if first:
            return ("-" if c < 0 else "") + mag + var
        return (" - " if c < 0 else " + ") + mag + var

    def _equation(self, a, b, rhs):
        return self._coef(a, "x", True) + self._coef(b, "y", False) + " = " + str(int(rhs))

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
        echelon = linear_systems.forward_elimination(swapped)
        return linear_systems.back_substitution(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
