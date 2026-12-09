import random
import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSolve2x2:
    name = "gauss_solve_2x2_swap"
    target_concepts = contracts.ConceptVector(frozenset({
        "back_substitution",
        "elementary_row_ops",
        "gauss_forward",
        "slae_matrix_form",
    }))
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if any(A[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient")
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "singular matrix")
        x = A.LUsolve(b)
        if any(not v.is_integer for v in x):
            return contracts.ParameterProblem(
                "degenerate_parameters", "non-integer solution")
        return None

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

    @staticmethod
    def _equation(a, c, d):
        def term(k, var, first):
            k = int(k)
            sign = "-" if k < 0 else "+"
            mag = abs(k)
            coef = "" if mag == 1 else str(mag)
            if first:
                return ("-" if k < 0 else "") + coef + var
            return " " + sign + " " + coef + var
        return term(a[0], "x", True) + term(a[1], "y", False) + " = " + str(int(c))

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation([A[0, 0], A[0, 1]], b[0, 0], None)
        e2 = self._equation([A[1, 0], A[1, 1]], b[1, 0], None)
        if language == "uk":
            head = "Розв'яжіть систему методом Гаусса: "
        else:
            head = "Solve the system by Gaussian elimination: "
        return head + e1 + "; " + e2 + "."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
