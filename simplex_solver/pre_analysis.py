import numpy as np
from rich.table import Table
from rich.console import Console
from collections import Counter

console = Console()


def generate_short_names(variable_names):
    """Gera nomes curtos únicos para variáveis, usando primeira letra + resolução de conflito."""
    counter = Counter()
    short_names = []
    for name in variable_names:
        base = name[0].lower()
        count = counter[base]
        counter[base] += 1
        short_name = base if count == 0 else base + str(count + 1)
        short_names.append(short_name)
    return short_names


def display_objective(problem, short_names):
    direction = "Maximizar" if problem.maximize else "Minimizar"
    terms = [
        f"{coef}·{var}" for coef, var in zip(problem.objective_coeffs, short_names)
    ]
    expression = " + ".join(terms)
    console.print(f"\n📈 [bold]{direction}[/bold] Z = {expression}")


def display_constraints(problem, short_names):
    table = Table(title="📏 Restrições originais")
    table.add_column("Restrição")
    for name in short_names:
        table.add_column(name, justify="right")
    table.add_column("≤", justify="right")
    table.add_column("RHS", justify="right")

    for row, rhs, name in zip(
        problem.constraint_matrix, problem.constraint_rhs, problem.constraint_names
    ):
        row_values = [f"{val:.2f}" for val in row]
        table.add_row(name, *row_values, "", f"{rhs:.2f}")
    console.print(table)


def display_standard_form(problem, short_names):
    num_constraints = problem.constraint_matrix.shape[0]
    slack_names = [f"s{i + 1}" for i in range(num_constraints)]
    all_names = short_names + slack_names

    table = Table(title="🔧 Forma padrão (com folgas)")
    table.add_column("Restrição")
    for name in all_names:
        table.add_column(name, justify="right")
    table.add_column("=", justify="right")
    table.add_column("RHS", justify="right")

    for i, (row, rhs) in enumerate(zip(problem.constraint_matrix, problem.constraint_rhs)):
        slack = [0.0] * num_constraints
        slack[i] = 1.0
        full_row = list(row) + slack
        row_values = [f"{val:.2f}" for val in full_row]
        table.add_row(problem.constraint_names[i], *row_values, "", f"{rhs:.2f}")

    console.print(table)


def run_pre_analysis(problem):
    short_names = generate_short_names(problem.variable_names)
    display_objective(problem, short_names)
    display_constraints(problem, short_names)
    display_standard_form(problem, short_names)
    print("\n" + "-" * 50 + "\n")
