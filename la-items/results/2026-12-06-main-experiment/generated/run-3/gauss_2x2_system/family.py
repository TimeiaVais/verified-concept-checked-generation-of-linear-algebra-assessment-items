import random

import sympy

from la_items import contracts
from la_items.steplib import linear_systems


class GaussSystem2x2:
    name = "gauss_2x2_system"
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

    def sample_parameters(self, seed: int) -> dict[str, sympy.Basic]:
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            sol = [rng.randint(-3, 3), rng.randint(-3, 3)]
            b = sympy.ImmutableMatrix(
                2,
                1,
                [
                    A[0, 0] * sol[0] + A[0, 1] * sol[1],
                    A[1, 0] * sol[0] + A[1, 1] * sol[1],
                ],
            )
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        if tuple(A.shape) != (2, 2) or tuple(b.shape) != (2, 1):
            return contracts.ParameterProblem(
                "degenerate_parameters", "wrong parameter shapes"
            )
        if any(v == 0 for v in A):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero coefficient in the system"
            )
        if any(abs(v) > 5 for v in list(A) + list(b)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "entries out of range"
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "the coefficient matrix is singular"
            )
        return None

    @staticmethod
    def _equation(a, c, rhs):
        a = int(a)
        c = int(c)
        rhs = int(rhs)
        if a == 1:
            first = "x"
        elif a == -1:
            first = "-x"
        else:
            first = f"{a}x"
        sign = "+" if c > 0 else "-"
        mag = abs(c)
        second = "y" if mag == 1 else f"{mag}y"
        return f"{first} {sign} {second} = {rhs}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            return f"Розв'яжіть систему методом Гаусса: {e1}; {e2}."
        return f"Solve the system by Gaussian elimination: {e1}; {e2}."

    def solve(self, parameters) -> sympy.Basic:
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters) -> sympy.Basic:
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return A.LUsolve(b)
