# Início da Seleção
import numpy as np

def initialize_tableau(c, A, b):
    m, n = A.shape
    tableau = np.zeros((m + 1, n + m + 1))
    tableau[:m, :n] = A
    tableau[:m, n:n + m] = np.eye(m)
    tableau[:m, -1] = b
    tableau[-1, :n] = -c
    return tableau

def choose_pivot(last_row):
    min_val = np.min(last_row)
    if min_val >= 0:
        return None
    return np.argmin(last_row)

def pivot_operation(tableau, row, col):
    tableau[row, :] /= tableau[row, col]
    for i in range(tableau.shape[0]):
        if i != row:
            tableau[i, :] -= tableau[i, col] * tableau[row, :]
    return tableau

def extract_solution(tableau, num_vars):
    solution = np.zeros(num_vars)
    for i in range(tableau.shape[0] - 1):
        col = np.where(np.isclose(tableau[i, :num_vars], 1))[0]
        if len(col) == 1:
            solution[col[0]] = tableau[i, -1]
    return solution, tableau[-1, -1]
import numpy as np


def print_tableau(
    tableau: np.ndarray,
    iteration: int,
    variable_names=None,
    constraint_names=None,
    pivot_row=None,
    pivot_col=None,
) -> None:
    num_constraints, total_cols = tableau.shape[0] - 1, tableau.shape[1]
    num_vars = total_cols - num_constraints - 1

    if variable_names is None:
        variable_names = [f"x{i + 1}" for i in range(num_vars)]
    if constraint_names is None:
        constraint_names = [f"s{i + 1}" for i in range(num_constraints)]

    slack_names = [f"s{i + 1}" for i in range(num_constraints)]
    col_names = variable_names + slack_names + ["RHS"]
    row_names = constraint_names + ["Z"]

    print(f"\n--- Iteração {iteration} ---")
    if pivot_row is not None and pivot_col is not None:
        print(
            f"👉 Pivô selecionado: linha '{row_names[pivot_row]}', coluna '{col_names[pivot_col]}'"
        )

    # Cabeçalho
    header = "      " + "".join(f"{name:>10}" for name in col_names)
    print(header)
    print("-" * len(header))

    # Corpo
    for i, row in enumerate(tableau):
        row_label = f"{row_names[i]:<6}"
        row_values = "".join(f"{val:10.4f}" for val in row)
        print(row_label + row_values)

from rich.table import Table
from rich.console import Console


def print_tableau_rich(
    tableau: np.ndarray,
    iteration: int,
    variable_names=None,
    constraint_names=None,
    pivot_row=None,
    pivot_col=None,
    is_final=False,
) -> None:
    console = Console()
    num_constraints, total_cols = tableau.shape[0] - 1, tableau.shape[1]
    num_vars = total_cols - num_constraints - 1

    if variable_names is None:
        variable_names = [f"x{i + 1}" for i in range(num_vars)]
    if constraint_names is None:
        constraint_names = [f"s{i + 1}" for i in range(num_constraints)]

    slack_names = [f"s{i + 1}" for i in range(num_constraints)]
    col_names = variable_names + slack_names + ["RHS"]
    row_names = ["Z"] + constraint_names
    
    title = f"Iteração {iteration}" if not is_final else "Solução Final"

    table = Table(title=title)

    # Adiciona cabeçalho
    table.add_column("Base")
    for col in col_names:
        table.add_column(col, justify="right")

    # Adiciona linhas
    for i, row in enumerate(tableau):
        row_label = row_names[i]
        row_data = [f"{val:.4f}" for val in row]
        table.add_row(row_label, *row_data)

    # Mostra pivô
    if pivot_row is not None and pivot_col is not None:
        console.print(
            f"\n👉 Pivô selecionado: linha '{row_names[pivot_row]}', coluna '{col_names[pivot_col]}'",
            style="bold green",
        )

    console.print(table)
    console.print("\n" + "-" * 50 + "\n")