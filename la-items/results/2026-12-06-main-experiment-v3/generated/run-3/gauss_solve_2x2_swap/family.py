import random

import sympy
from la_items import contracts
from la_items.steplib import linear_systems


class GaussSolve2x2:
    name = "gauss_solve_2x2_swap"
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

    def sample_parameters(self, seed: int) -> dict:
        rng = random.Random(seed)
        while True:
            a = [[rng.randint(-5, 5) for _ in range(2)] for _ in range(2)]
            sol = [rng.randint(-5, 5) for _ in range(2)]
            bvals = [
                a[0][0] * sol[0] + a[0][1] * sol[1],
                a[1][0] * sol[0] + a[1][1] * sol[1],
            ]
            if any(abs(v) > 5 for v in bvals):
                continue
            params = {
                "A": sympy.ImmutableMatrix(a),
                "b": sympy.ImmutableMatrix([[bvals[0]], [bvals[1]]]),
            }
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
                "degenerate_parameters",
                "zero coefficient: equation form would change",
            )
        if A.det() == 0:
            return contracts.ParameterProblem(
                "answer_not_unique", "coefficient matrix is singular"
            )
        return None

    @staticmethod
    def _equation(c1, c2, rhs):
        c1 = int(c1)
        c2 = int(c2)
        if c1 == 1:
            first = "x"
        elif c1 == -1:
            first = "-x"
        else:
            first = f"{c1}x"
        sign = "+" if c2 > 0 else "-"
        mag = abs(c2)
        second = "y" if mag == 1 else f"{mag}y"
        return f"{first} {sign} {second} = {int(rhs)}"

    def render_question(self, parameters, language) -> str:
        A = parameters["A"]
        b = parameters["b"]
        e1 = self._equation(A[0, 0], A[0, 1], b[0, 0])
        e2 = self._equation(A[1, 0], A[1, 1], b[1, 0])
        if language == "uk":
            head = "Розв'яжіть систему методом Гаусса: "
        else:
            head = "Solve the system by Gaussian elimination: "
        return f"{head}{e1}; {e2}."

    def solve(self, parameters):
        aug = linear_systems.augmented_matrix(parameters["A"], parameters["b"])
        swapped = linear_systems.swap_rows(aug, 0, 1)
        echelon = linear_systems.forward_elimination_2x2(swapped)
        return linear_systems.back_substitution_2x2(echelon)

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        b = sympy.Matrix(parameters["b"])
        return sympy.ImmutableMatrix(A.LUsolve(b))
