import random

import sympy

from la_items import contracts
from la_items.steplib import linear_systems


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
            a = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(2, 1, [rng.randint(-5, 5) for _ in range(2)])
            params = {"A": a, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        a = parameters["A"]
        b = parameters["b"]
        entries = list(a) + list(b)
        if any(abs(v) > 5 for v in entries):
            return contracts.ParameterProblem(
                "degenerate_parameters", "entries out of range"
            )
        if any(a[i, j] == 0 for i in range(2) for j in range(2)):
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "zero coefficient: the row swap and elimination would be degenerate "
                "and the sentence form needs every term",
            )
        if sympy.Matrix(a).det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "singular coefficient matrix"
            )
        sol = sympy.Matrix(a).LUsolve(sympy.Matrix(b))
        if any(not v.is_integer for v in sol):
            return contracts.ParameterProblem(
                "degenerate_parameters", "solution is not integer"
            )
        return None

    @staticmethod
    def _equation(c1, c2, rhs):
        c1 = int(c1)
        c2 = int(c2)
        rhs = int(rhs)
        if c1 == 1:
            first = "x"
        elif c1 == -1:
            first = "-x"
        else:
            first = f"{c1}x"
        sign = "+" if c2 > 0 else "-"
        mag = abs(c2)
        second = "y" if mag == 1 else f"{mag}y"
        return f"{first} {sign} {second} = {rhs}"

    def render_question(self, parameters, language):
        a = parameters["A"]
        b = parameters["b"]
        eq1 = self._equation(a[0, 0], a[0, 1], b[0, 0])
        eq2 = self._equation(a[1, 0], a[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {eq1}; {eq2}."
        return f"Solve the system by Gaussian elimination: {eq1}; {eq2}."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        a = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(a.LUsolve(b))
