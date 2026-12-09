import random
import sympy
from la_items import contracts
from la_items.steplib import linear_systems


def _term(coef, var, first):
    c = int(coef)
    if first:
        if c == 1:
            return var
        if c == -1:
            return "-" + var
        return str(c) + var
    sign = "+" if c > 0 else "-"
    a = abs(c)
    return sign + " " + (var if a == 1 else str(a) + var)


def _equation(a, b, c):
    return _term(a, "x", True) + " " + _term(b, "y", False) + " = " + str(int(c))


class GaussSolve2x2:
    name = "gauss_2x2_system"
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
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            sol = sympy.Matrix([rng.randint(-5, 5), rng.randint(-5, 5)])
            b = sympy.ImmutableMatrix(sympy.Matrix(A) * sol)
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if any(A[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "A zero coefficient makes elimination trivial or equations degenerate.",
            )
        if sympy.Matrix(A).det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "The coefficient matrix is singular."
            )
        if b[0, 0] == 0 and b[1, 0] == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "Zero right-hand side."
            )
        return None

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = _equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = _equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return "Розв'яжіть систему методом Гаусса: " + e1 + "; " + e2 + "."
        return "Solve the system by Gaussian elimination: " + e1 + "; " + e2 + "."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
