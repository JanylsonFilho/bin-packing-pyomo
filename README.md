# Bin Packing Optimization Project

This project implements a solution for the Bin Packing Problem using Python and Linear Programming. The goal is to minimize the total number of boxes required to pack a list of items, strictly adhering to weight and quantity constraints.

It was developed as a study project to apply Operational Research concepts using the Pyomo library.

## Problem Description

The script reads a list of items and their weights from a CSV file and calculates the optimal distribution of these items into boxes. The optimization model considers the following constraints:

1. **Max Capacity:** Each box supports a maximum of 10kg.
2. **Minimum Fill Rate:** Used boxes must be at least 60% full (minimum 6kg).
3. **Item Limit:** Each box can contain a maximum of 3 items.
4. **Single Allocation:** Every item must be assigned to exactly one box.

## Technologies Used

* **Python 3**
* **Pandas:** For data manipulation and CSV reading.
* **Pyomo:** For mathematical modeling and optimization.
* **HiGHS (via appsi_highs):** The linear solver used to find the optimal solution.

## Prerequisites

Before running the project, ensure you have Python installed. You will need to install the required libraries and a solver.

```bash
pip install pandas pyomo
```

Note: You also need a solver installed. This script is configured to use `appsi_highs` (available in newer Pyomo versions) or you can install `glpk`.

## How to Run

1. Clone this repository.
2. Ensure the input file `itens_100.csv` is in the same directory as the script. The CSV must contain at least `item` and `peso` columns.
3. Run the script:

```bash
python main.py
```

## Output

The script outputs the solver status, the total number of boxes used, and a detailed list of which items were placed in each box along with the total weight per box.

---

# Projeto de Otimização de Empacotamento

Este projeto implementa uma solução para o Problema de Empacotamento (Bin Packing Problem) utilizando Python e Programação Linear. O objetivo é minimizar o número total de caixas necessárias para alocar uma lista de itens, respeitando restrições rígidas de peso e quantidade.

O código foi desenvolvido como um projeto de estudo para aplicar conceitos de Pesquisa Operacional utilizando a biblioteca Pyomo.

## Descrição do Problema

O script lê uma lista de itens e seus pesos a partir de um arquivo CSV e calcula a distribuição ótima desses itens em caixas. O modelo de otimização considera as seguintes restrições:

* **Capacidade Máxima:** Cada caixa suporta no máximo 10kg.
* **Taxa Mínima de Preenchimento:** Caixas utilizadas devem ter pelo menos 60% de ocupação (mínimo de 6kg).
* **Limite de Itens:** Cada caixa pode conter no máximo 3 itens.
* **Alocação Única:** Todo item deve ser alocado em exatamente uma caixa.

## Tecnologias Utilizadas

* **Python 3**
* **Pandas:** Para manipulação de dados e leitura do CSV.
* **Pyomo:** Para modelagem matemática e otimização.
* **HiGHS (via appsi_highs):** Solver linear utilizado para encontrar a solução ótima.

## Pré-requisitos

Antes de executar o projeto, certifique-se de ter o Python instalado. Você precisará instalar as bibliotecas necessárias.

```bash
pip install pandas pyomo
```

Nota: É necessário ter um solver instalado. O script está configurado para usar o `appsi_highs` (disponível em versões mais recentes do Pyomo), mas também é compatível com `glpk`.

## Como Executar

1. Clone este repositório.
2. Certifique-se de que o arquivo de entrada `itens_100.csv` está no mesmo diretório do script. O CSV deve conter as colunas `item` e `peso`.
3. Execute o script:

```bash
python main.py
```

## Saída (Output)

O script exibe no terminal o status do solver, o número total de caixas utilizadas e um relatório detalhado informando quais itens foram colocados em cada caixa, bem como o peso total acumulado.
