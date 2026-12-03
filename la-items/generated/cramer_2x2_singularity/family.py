import random
import sympy
from la_items import contracts
from la_items.steplib import determinants
from la_items.steplib import linear_systems


class CramerSingularityFamily:
    name = "cramer_2x2_singularity"
    target_concepts = contracts.ConceptVector(
        frozenset({"cramer_rule", "det_2x2", "singularity"})
    )
    parameter_shapes = {"A": (2, 2), "b": (2, 1)}

    def sample_parameters(self, seed):
        rng = random.Random(seed)
        while True:
            A = sympy.ImmutableMatrix(
                2, 2, [rng.randint(-5, 5) for _ in range(4)]
            )
            b = sympy.ImmutableMatrix(
                2, 1, [rng.randint(-5, 5) for _ in range(2)]
            )
            params = {"A": A, "b": b}
            if self.find_parameter_problem(params) is None:
                return params

    def find_parameter_problem(self, parameters):
        A = parameters["A"]
        if A.det() == 0:
            return contracts.ParameterProblem(
                "degenerate_parameters", "det A is zero"
            )
        if all(e == 0 for e in A.row(0)) or all(e == 0 for e in A.row(1)):
            return contracts.ParameterProblem(
                "degenerate_parameters", "zero row"
            )
        return None

    def render_question(self, parameters, language):
        A = parameters["A"]
        b = parameters["b"]

        def term(c, v, first):
            if c == 0:
                return ""
            sign = "-" if c < 0 else "+"
            mag = abs(c)
            body = v if mag == 1 else str(mag) + v
            if first:
                return ("-" if c < 0 else "") + body
            return " " + sign + " " + body

        eqs = []
        for i in range(2):
            s = ""
            first = True
            for j, v in enumerate(("x", "y")):
                t = term(A[i, j], v, first)
                if t:
                    first = False
                s += t
            eqs.append(s + " = " + str(b[i, 0]))
        body = "; ".join(eqs)
        if language == "uk":
            return "Розв'яжіть систему за формулами Крамера: " + body + "."
        return "Solve the system by Cramer's rule: " + body + "."

    def solve(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        check = linear_systems.check_nonsingular(A)
        d = determinants.det_2x2(A)
        sol = linear_systems.cramer_rule_2x2(A, b)
        return sol

    def compute_reference_answer(self, parameters):
        A = parameters["A"]
        b = parameters["b"]
        return A.LUsolve(b)
