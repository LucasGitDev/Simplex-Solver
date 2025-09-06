import numpy as np
from simplex_solver.analysis import get_binding_constraints, get_shadow_prices


def test_get_binding_constraints():
    # Cria um tableau artificial com RHS ~0 na linha 0 e positivo na linha 1
    tableau = np.array([[1, 0, 0, 0, 0.000001], [0, 1, 0, 0, 50], [0, 0, 0, 0, 2000]])
    binding = get_binding_constraints(tableau, tolerance=1e-4)
    assert binding == [0], f"Esperava binding na linha 0, obtido {binding}"


def test_get_shadow_prices():
    # Tableau com 2 variáveis, 2 restrições e custos reduzidos conhecidos
    tableau = np.array(
        [[1, 0, 0, 0, 70], [0, 1, 0, 0, 20], [0, 0, -5, -10, 2000]], dtype=float
    )
    shadow_prices = get_shadow_prices(tableau)
    expected = np.array([-5, -10])
    assert np.allclose(
        shadow_prices, expected
    ), f"Esperava {expected}, obtido {shadow_prices}"
