from typing import List
import numpy as np


class Problem:
    """
    Representa um problema de Programação Linear para ser resolvido pelo algoritmo Simplex.

    Esta classe encapsula todos os dados necessários para definir um problema, incluindo:
    - função objetivo (maximizar ou minimizar),
    - restrições,
    - nomes das variáveis e das restrições.

    Atributos:
        objective_coeffs (np.ndarray): Vetor com os coeficientes da função objetivo.
            Ex.: [12, 60] → 12 por unidade de x1, 60 por unidade de x2.
        constraint_matrix (np.ndarray): Matriz com os coeficientes das restrições.
            Cada linha representa uma restrição.
            Ex.: [[6, 30], [6, 45], [6, 24]].
        constraint_rhs (np.ndarray): Vetor com o lado direito das restrições (recursos disponíveis).
            Ex.: [2160, 1320, 900].
        constraint_names (List[str]): Lista com os nomes das restrições.
            Ex.: ["Usinagem", "Pintura", "Montagem"].
        variable_names (List[str]): Lista com os nomes das variáveis.
            Ex.: ["Carrinhos", "Triciclos"].
        maximize (bool): Indica se o problema é de maximização (True) ou minimização (False).
            Por padrão, True.

    Exemplo de uso:
        problem = Problem(
            objective_coeffs=np.array([12, 60]),
            constraint_matrix=np.array([
                [6, 30],
                [6, 45],
                [6, 24]
            ]),
            constraint_rhs=np.array([2160, 1320, 900]),
            constraint_names=["Usinagem", "Pintura", "Montagem"],
            variable_names=["Carrinhos", "Triciclos"],
            maximize=True
        )
    """

    def __init__(
        self,
        objective_coeffs: np.ndarray,
        constraint_matrix: np.ndarray,
        constraint_rhs: np.ndarray,
        constraint_names: List[str],
        variable_names: List[str],
        maximize: bool = True,
    ):
        self.objective_coeffs = objective_coeffs
        self.constraint_matrix = constraint_matrix
        self.constraint_rhs = constraint_rhs
        self.constraint_names = constraint_names
        self.variable_names = variable_names
        self.maximize = maximize

    def get_standard_objective(self) -> np.ndarray:
        """
        Retorna a função objetivo no formato esperado pelo Simplex.

        Se o problema for de maximização, retorna os coeficientes como foram passados.
        Se for de minimização, retorna os coeficientes multiplicados por -1,
        pois o Simplex resolve problemas como maximização por padrão.

        Returns:
            np.ndarray: Vetor com a função objetivo ajustada para o Simplex.
        """
        return self.objective_coeffs if self.maximize else -self.objective_coeffs
