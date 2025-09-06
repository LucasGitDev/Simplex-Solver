import numpy as np
from simplex_solver.tableau import (
    initialize_tableau, choose_pivot, pivot_operation, extract_solution
)

def test_initialize_tableau():
    c = np.array([3, 2])
    A = np.array([[2, 1], [1, 2]])
    b = np.array([100, 150])
    tableau = initialize_tableau(c, A, b)
    assert tableau.shape == (3, 5)
    assert np.allclose(tableau[0, :2], [2, 1])
    assert np.allclose(tableau[1, :2], [1, 2])
    assert np.allclose(tableau[-1, :2], [-3, -2])

def test_choose_pivot():
    last_row = np.array([-3, -2, 0, 0, 0])
    pivot = choose_pivot(last_row)
    assert pivot == 0

def test_pivot_operation():
    tableau = np.array([
        [2, 1, 1, 0, 100],
        [1, 2, 0, 1, 150],
        [-3, -2, 0, 0, 0]
    ], dtype=float)
    # Fazendo pivot na linha 1, coluna 0
    new_tableau = pivot_operation(tableau, 0, 0)
    assert np.isclose(new_tableau[0, 0], 1.0)
    assert np.isclose(new_tableau[0, -1], 50.0)

def test_extract_solution():
    tableau = np.array([
        [1, 0, 0, 0, 70],
        [0, 1, 0, 0, 20],
        [0, 0, 0, 0, 2040]
    ], dtype=float)
    solution, optimal = extract_solution(tableau, 2)
    assert np.allclose(solution, [70, 20])
    assert np.isclose(optimal, 2040)
