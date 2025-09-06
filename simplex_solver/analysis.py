import numpy as np
from typing import List, Dict


def get_binding_constraints(tableau: np.ndarray, tolerance: float = 1e-5) -> List[int]:
    """
    Identifica restrições economicamente ativas (binding) no tableau final.

    Uma restrição é considerada ativa se:
    - a sobra for ≈ 0 (geométrica), ou
    - o preço sombra for significativamente diferente de 0 (econômica).

    Args:
        tableau (np.ndarray): Tableau final do Simplex.
        tolerance (float, opcional): Tolerância para identificar zero.

    Returns:
        List[int]: Lista de índices das restrições ativas.
    """
    num_constraints = tableau.shape[0] - 1
    num_variables = tableau.shape[1] - num_constraints - 1

    slack = tableau[:num_constraints, -1]
    shadow_prices = tableau[-1, num_variables : num_variables + num_constraints]

    binding = []
    for i in range(num_constraints):
        if abs(slack[i]) < tolerance or abs(shadow_prices[i]) > tolerance: # Explicação: Se a sobra for ≈ 0 ou o preço sombra for significativamente diferente de 0, a restrição é ativa.
            binding.append(i)
    return binding


def get_shadow_prices(tableau: np.ndarray) -> np.ndarray:
    """
    Extrai os preços sombra (shadow prices) do tableau final do Simplex.

    Os preços sombra representam quanto o valor ótimo (lucro ou custo) aumentaria
    por unidade adicional disponível do recurso associado à restrição.

    Args:
        tableau (np.ndarray): Tableau final do Simplex.

    Returns:
        np.ndarray: Vetor com os preços sombra para cada restrição.
    """
    num_constraints = tableau.shape[0] - 1
    num_variables = tableau.shape[1] - num_constraints - 1
    return tableau[-1, num_variables : num_variables + num_constraints]


def explain_analysis(
    tableau: np.ndarray, constraint_names: List[str]
) -> Dict[str, str]:
    """
    Gera uma explicação em linguagem natural da análise pós-otimização do Simplex.

    Para cada restrição, informa se ela está ativa ou não, e qual o impacto esperado
    no valor ótimo se aumentarmos o recurso (baseado no preço sombra).

    Args:
        tableau (np.ndarray): Tableau final do Simplex.
        constraint_names (List[str]): Lista com os nomes das restrições.

    Returns:
        Dict[str, str]: Dicionário mapeando o nome da restrição para a explicação gerada.
    """
    binding = get_binding_constraints(tableau)
    shadow_prices = get_shadow_prices(tableau)
    explanations = {}

    for i, name in enumerate(constraint_names):
        price = shadow_prices[i]
        if i in binding:
            explanations[name] = (
                f"✅ A restrição '{name}' está ativa. "
                f"Aumentar o recurso em 1 unidade aumentaria o lucro em aproximadamente {price:.2f}."
            )
        else:
            explanations[name] = (
                f"ℹ️ A restrição '{name}' não está ativa. "
                f"Aumentar o recurso não traria ganho imediato no lucro (preço sombra ≈ {price:.2f})."
            )

    return explanations
