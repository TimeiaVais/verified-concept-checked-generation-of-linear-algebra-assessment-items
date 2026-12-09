import random

import sympy
from la_items import contracts
from la_items.steplib import determinants, eigenvalues


class EigenvaluesViaCharPoly2x2:
    name = "eigenvalues_via_char_poly_2x2"
    target_concepts = contracts.ConceptVector(
        frozenset({
            "characteristic_polynomial",
            "det_2x2",
            "eigenvalue",
            "matrix_linear_ops",
        })
    )
    parameter_shapes = {"A": (2, 2)}

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            entries = [rng.randint(-5, 5) for _ in range(4)]
            params = {"A": sympy.ImmutableMatrix(2, 2, entries)}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.shape != (2, 2):
            return contracts.ParameterProblem(
                "degenerate_parameters", "A must be 2x2.")
        for v in A:
            if not v.is_Integer or abs(int(v)) > 5:
                return contracts.ParameterProblem(
                    "degenerate_parameters", "Entries must be integers in [-5, 5].")
        tr = A[0, 0] + A[1, 1]
        det = A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]
        disc = tr * tr - 4 * det
        if disc <= 0:
            return contracts.ParameterProblem(
                "degenerate_parameters",
                "Eigenvalues must be real and distinct.")
        root = sympy.sqrt(disc)
        if not root.is_Integer:
            return contracts.ParameterProblem(
                "answer_not_unique",
                "Eigenvalues must be integers for a clean answer.")
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        text = "[[{}, {}], [{}, {}]]".format(A[0, 0], A[0, 1], A[1, 0], A[1, 1])
        if language == "uk":
            return ("Знайдіть власні значення матриці A за допомогою "
                    "характеристичного многочлена, A = " + text +
                    ". Запишіть їх у порядку зростання.")
        return ("Find the eigenvalues of A using the characteristic polynomial, A = "
                + text + ". List them in increasing order.")

    def solve(self, parameters):
        return eigenvalues.eigenvalues_2x2(parameters["A"])

    def compute_reference_answer(self, parameters):
        A = sympy.Matrix(parameters["A"])
        vals = []
        for value, mult in A.eigenvals().items():
            vals.extend([value] * mult)
        vals.sort()
        return sympy.ImmutableMatrix(len(vals), 1, vals)
