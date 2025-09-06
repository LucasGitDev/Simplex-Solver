import numpy as np
from simplex_solver.problem import Problem


def get_venix_problem():
    c = np.array([12, 60])
    A = np.array([[6, 30], [6, 45], [6, 24]])
    b = np.array([2160, 1320, 900])
    constraint_names = ["Usinagem", "Pintura", "Montagem"]
    variable_names = ["Carrinhos", "Triciclos"]

    return Problem(c, A, b, constraint_names, variable_names, maximize=True)
