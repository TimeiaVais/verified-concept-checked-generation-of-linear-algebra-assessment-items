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
        return f"{c}{var}"
    sign = "+" if c > 0 else "-"
    a = abs(c)
    return f" {sign} {var}" if a == 1 else f" {sign} {a}{var}"


def _equation(a, b, c):
    return f"{_term(a, 'x', True)}{_term(b, 'y', False)} = {int(c)}"


class GaussSolve2x2:
    name = "gauss_solve_2x2"
    target_concepts = contracts.ConceptVector(
        frozenset(
            {
                "back_substitution",
                "elementary_row_ops",
                "gauss_forward",
                "slae_matrix_form",
            }
        )
    )
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]) for _ in range(4)]
            )
            sol = sympy.Matrix([rng.randint(-3, 3), rng.randint(-3, 3)])
            b = sympy.ImmutableMatrix(A * sol)
            if any(abs(v) > 5 for v in b):
                continue
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if A.shape != (2, 2) or b.shape != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong parameter shapes"
            )
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient in the system"
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "singular coefficient matrix"
            )
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]
        eq1 = _equation(A[0, 0], A[0, 1], b[0, 0])
        eq2 = _equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {eq1}; {eq2}."
        return f"Solve the system by Gaussian elimination: {eq1}; {eq2}."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.inv() * b)
