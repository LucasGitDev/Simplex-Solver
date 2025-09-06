import numpy as np
from simplex_solver.solver import simplex
from simplex_solver.problems import get_venix_problem

def test_venix():
    c, A, b = get_venix_problem()
    solution, optimal = simplex(c, A, b)
    assert np.isclose(solution[0], 70)
    assert np.isclose(solution[1], 20)
    assert np.isclose(optimal, 2040)
    
