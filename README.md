# Simplex Solver

Um solucionador do algoritmo Simplex genérico implementado em Python com exemplos práticos para problemas de Programação Linear.

## 📋 Descrição

Este projeto implementa o algoritmo Simplex para resolver problemas de Programação Linear (PL). O solucionador é capaz de encontrar soluções ótimas para problemas de maximização e minimização com restrições lineares.

### Características

- ✅ Implementação completa do algoritmo Simplex
- ✅ Suporte para problemas de maximização e minimização
- ✅ Interface intuitiva para definição de problemas
- ✅ Visualização detalhada do tableau durante a execução
- ✅ Análise de pré-otimalidade e pós-otimalidade
- ✅ Testes unitários e de integração abrangentes
- ✅ Documentação rica com exemplos práticos

## 🛠️ Instalação

### Pré-requisitos

- Python 3.11 ou superior
- Poetry (gerenciador de dependências)

### Configuração do ambiente

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd simplex_solver
```

2. Instale as dependências usando Poetry:
```bash
poetry install
```

3. Ative o ambiente virtual:
```bash
poetry shell
```

## 🚀 Uso

### Exemplo básico

```python
import numpy as np
from simplex_solver import Problem, simplex

# Definir um problema de maximização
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

# Resolver o problema
solution, optimal_value, tableau = simplex(problem, verbose=True)

print(f"Solução ótima: {solution}")
print(f"Valor ótimo: {optimal_value}")
```

### Estrutura do projeto

```
simplex_solver/
├── simplex_solver/          # Código principal
│   ├── __init__.py
│   ├── problem.py          # Classe Problem para definir problemas
│   ├── solver.py           # Implementação do algoritmo Simplex
│   ├── tableau.py          # Operações com tableau
│   ├── analysis.py         # Análise pós-otimalidade
│   ├── pre_analysis.py     # Análise pré-otimalidade
│   └── problems.py         # Exemplos de problemas
├── tests/                   # Testes unitários e de integração
├── docs/                    # Documentação adicional
└── pyproject.toml          # Configuração do projeto
```

## 🧪 Testes

Execute os testes usando Poetry:

```bash
# Todos os testes
poetry run test

# Apenas testes de integração
poetry run test-integration

# Com cobertura
poetry run pytest --cov=simplex_solver
```

## 🔧 Desenvolvimento

### Formatação de código

```bash
# Formatar código
poetry run format

# Verificar linting
poetry run lint
```

### Dependências de desenvolvimento

- `pytest`: Framework de testes
- `black`: Formatador de código
- `ruff`: Linter
- `rich`: Saída colorida e rica no terminal

## 📚 Exemplos

O projeto inclui vários exemplos práticos de problemas de Programação Linear:

1. **Problema de Produção**: Maximização de lucro na fabricação de produtos
2. **Problema de Transporte**: Minimização de custos de transporte
3. **Problema de Dieta**: Minimização de custos mantendo requisitos nutricionais

Consulte o arquivo `simplex_solver/problems.py` para ver implementações completas.

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Contato

Lucas - devlucasteles@gmail.com

## 🎓 Contexto Acadêmico

Este projeto foi desenvolvido como parte da disciplina M210 (Programação Linear) e serve como material de estudo e implementação prática dos conceitos do algoritmo Simplex.

