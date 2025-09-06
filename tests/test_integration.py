import numpy as np
from simplex_solver.solver import simplex
from simplex_solver.tableau import initialize_tableau, print_tableau
from simplex_solver.problems import get_venix_problem
from simplex_solver.analysis import get_binding_constraints, get_shadow_prices


# Início da Seleção
def test_full_integration():
    from simplex_solver.analysis import explain_analysis
    from simplex_solver.pre_analysis import run_pre_analysis

    problem = get_venix_problem()
    run_pre_analysis(problem)
    solution, optimal, tableau = simplex(problem, verbose=True)

    print("\n✅ Resultado do teste de integração:")
    for var_name, value in zip(problem.variable_names, solution):
        print(f"{var_name}: {value:.2f}")
    print(f"Lucro ótimo: R$ {optimal:.2f}")

    explanations = explain_analysis(tableau, problem.constraint_names)
    print("\n📊 Análise detalhada do problema:")
    for name, explanation in explanations.items():
        print(explanation)

    # Asserts básicos para garantir resultado esperado
    assert np.isclose(solution[0], 70)
    assert np.isclose(solution[1], 20)
    assert np.isclose(optimal, 2040)
# Fim da Seleção
