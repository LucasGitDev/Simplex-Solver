import numpy as np
from .tableau import initialize_tableau, choose_pivot, pivot_operation, extract_solution, print_tableau_rich
from .problem import Problem

def simplex(problem: Problem, verbose=False):
    c = problem.get_standard_objective()
    A = problem.constraint_matrix
    b = problem.constraint_rhs

    tableau = initialize_tableau(c, A, b)
    iteration = 0

    if verbose:
        print_tableau_rich(
            tableau,
            iteration,
            variable_names=problem.variable_names,
            constraint_names=problem.constraint_names,
        )


    while True:
        pivot_col = choose_pivot(tableau[-1, :-1])
        if pivot_col is None:
            break

        ratios = [
            (
                tableau[i, -1] / tableau[i, pivot_col]
                if tableau[i, pivot_col] > 0
                else np.inf
            )
            for i in range(A.shape[0])
        ]
        pivot_row = np.argmin(ratios)

        if np.all(tableau[:, pivot_col] <= 0):
            raise Exception("Problema ilimitado")

        if verbose:
            if verbose:
                print_tableau_rich(
                    tableau,
                    iteration + 1,
                    variable_names=problem.variable_names,
                    constraint_names=problem.constraint_names,
                    pivot_row=pivot_row,
                    pivot_col=pivot_col
                )

        tableau[pivot_row, :] /= tableau[pivot_row, pivot_col]
        for i in range(A.shape[0] + 1):
            if i != pivot_row:
                tableau[i, :] -= tableau[i, pivot_col] * tableau[pivot_row, :]

        iteration += 1
        
    if verbose:
        print_tableau_rich(
            tableau,
            iteration,
            variable_names=problem.variable_names,
            constraint_names=problem.constraint_names,
            pivot_row=pivot_row,
            pivot_col=pivot_col,
            is_final=True,
        )

    solution, optimal_value = extract_solution(tableau, A.shape[1])
    return solution, optimal_value, tableau
