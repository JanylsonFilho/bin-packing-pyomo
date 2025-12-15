import pandas as pd
import pyomo.environ as pyo

# --- 1. Carregamento e Preparação dos Dados ---
# Lê o arquivo CSV conforme solicitado no trabalho 
try:
    df_itens = pd.read_csv('itens_100.csv')
except FileNotFoundError:
    # Caso o arquivo não esteja no mesmo diretório, criamos um dataframe de exemplo baseado na estrutura
    print("Arquivo CSV não encontrado. Certifique-se de que 'itens_100.csv' está na pasta.")
    exit()

# Dicionário de pesos: {id_item: peso}
# O PDF diz que C = 10kg [cite: 27]
CAPACIDADE_MAX = 10
# Critério Adicional 2: Taxa mínima de 60% (0.6 * 10 = 6kg) [cite: 32]
CAPACIDADE_MIN = 0.6 * CAPACIDADE_MAX
# Critério Adicional 1: Máximo de 3 itens por caixa [cite: 31]
MAX_ITENS = 3

# Listas de índices
N_ITENS = len(df_itens)
# No pior cenário, usamos 1 caixa por item (N caixas).
# Criamos conjuntos para facilitar a iteração no Pyomo
lista_itens = df_itens['item'].tolist()
lista_caixas = list(range(1, N_ITENS + 1)) 
pesos = dict(zip(df_itens['item'], df_itens['peso']))

# --- 2. Modelagem com Pyomo [cite: 42, 47] ---

model = pyo.ConcreteModel()

# Variáveis de Decisão
# x[i, j] = 1 se o item 'i' está na caixa 'j'
model.x = pyo.Var(lista_itens, lista_caixas, within=pyo.Binary)

# y[j] = 1 se a caixa 'j' é usada
model.y = pyo.Var(lista_caixas, within=pyo.Binary)

# Função Objetivo: Minimizar o número de caixas usadas (soma de y[j]) [cite: 22]
model.obj = pyo.Objective(expr=sum(model.y[j] for j in lista_caixas), sense=pyo.minimize)

# --- Restrições ---

# Restrição 1: Cada item deve estar em exatamente uma caixa 
def regra_item_unico(model, i):
    return sum(model.x[i, j] for j in lista_caixas) == 1
model.restricao_item = pyo.Constraint(lista_itens, rule=regra_item_unico)

# Restrição 2: Respeitar a capacidade máxima da caixa (10kg) se a caixa for usada
# Se y[j] for 0, a soma deve ser 0. Se y[j] for 1, soma <= 10.
def regra_capacidade_max(model, j):
    return sum(pesos[i] * model.x[i, j] for i in lista_itens) <= CAPACIDADE_MAX * model.y[j]
model.restricao_capacidade = pyo.Constraint(lista_caixas, rule=regra_capacidade_max)

# Restrição 3 (Critério Adicional 1): Máximo de 3 itens por caixa [cite: 31]
def regra_max_itens(model, j):
    return sum(model.x[i, j] for i in lista_itens) <= MAX_ITENS * model.y[j]
model.restricao_max_itens = pyo.Constraint(lista_caixas, rule=regra_max_itens)

# Restrição 4 (Critério Adicional 2): Mínimo de 60% de preenchimento se a caixa for usada [cite: 32]
# soma_pesos >= 6 * y[j]. Se y[j]=0, 0 >= 0 (ok). Se y[j]=1, soma >= 6.
def regra_min_preenchimento(model, j):
    return sum(pesos[i] * model.x[i, j] for i in lista_itens) >= CAPACIDADE_MIN * model.y[j]
model.restricao_min_preenchimento = pyo.Constraint(lista_caixas, rule=regra_min_preenchimento)

# --- 3. Resolução (Solver)  ---

# O PDF sugere o solver HiGHS via appsi_highs ou glpk
solver = pyo.SolverFactory("appsi_highs") # Ou "glpk" se tiver instalado

# Ajuste de tempo limite (opcional, pois problemas inteiros podem demorar)
# solver.options['time_limit'] = 60 

print("Iniciando otimização... Aguarde.")
results = solver.solve(model)

# --- 4. Relatório de Saída  ---

print(f"\nStatus da Solução: {results.solver.termination_condition}")

if results.solver.termination_condition == pyo.TerminationCondition.optimal:
    total_caixas = int(pyo.value(model.obj))
    print(f"Total de Caixas Utilizadas: {total_caixas}")
    print("-" * 50)
    
    caixas_usadas = []
    
    for j in lista_caixas:
        if pyo.value(model.y[j]) > 0.5: # Checa se a caixa foi usada (considerando precisão flutuante)
            itens_na_caixa = []
            peso_atual = 0
            for i in lista_itens:
                if pyo.value(model.x[i, j]) > 0.5:
                    itens_na_caixa.append(i)
                    peso_atual += pesos[i]
            
            # Adiciona ao relatório
            print(f"Caixa {j}: Peso Total = {peso_atual}kg | Itens: {itens_na_caixa}")
            
            # Verificação visual dos critérios
            if peso_atual < CAPACIDADE_MIN:
                print(f"  [AVISO] Caixa {j} abaixo do peso mínimo!")
            if len(itens_na_caixa) > MAX_ITENS:
                print(f"  [AVISO] Caixa {j} excedeu limite de itens!")
    
    print("-" * 50)
    print("Relatório gerado com sucesso.")
else:
    print("Não foi encontrada uma solução ótima. Verifique se os critérios são factíveis para os dados fornecidos.")