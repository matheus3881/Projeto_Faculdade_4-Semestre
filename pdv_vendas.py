import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# --- Configuração dos Dados ---
num_registros = 1000
data_inicio = datetime(2025, 1, 1)
data_fim = datetime(2025, 11, 4)

# Listas de opções para simulação
produtos = {
    'Alimentos': ['Sanduíche Natural', 'Suco de Laranja', 'Café Espresso', 'Salgado Assado', 'Bolo de Chocolate'],
    'Bebidas': ['Água Mineral', 'Refrigerante Lata', 'Cerveja Artesanal', 'Energético'],
    'Outros': ['Carregador Portátil', 'Fone de Ouvido', 'Capa de Celular']
}

metodos_pagamento = ['PIX', 'Cartão de Crédito', 'Cartão de Débito', 'Dinheiro']

# --- Geração dos Dados ---
dados = []

for _ in range(num_registros):
    # Escolher categoria e produto
    categoria = random.choice(list(produtos.keys()))
    produto = random.choice(produtos[categoria])
    
    # Gerar data e hora aleatória no intervalo
    delta_tempo = data_fim - data_inicio
    tempo_adicional = timedelta(seconds=random.randint(0, int(delta_tempo.total_seconds())))
    data_hora = data_inicio + tempo_adicional
    
    # Gerar valores numéricos
    quantidade = random.randint(1, 3)
    
    if categoria == 'Alimentos':
        preco_unitario = round(random.uniform(5.0, 15.0), 2)
    elif categoria == 'Bebidas':
        preco_unitario = round(random.uniform(3.0, 12.0), 2)
    else: # Outros
        preco_unitario = round(random.uniform(20.0, 100.0), 2)
        
    preco_total = round(quantidade * preco_unitario, 2)
    
    # Escolher método de pagamento (dando preferência ao PIX e Crédito)
    metodo = random.choices(metodos_pagamento, weights=[0.4, 0.3, 0.2, 0.1], k=1)[0]
    
    # Adicionar à lista
    dados.append({
        'ID_Transacao': f'TR-{1001 + _}',
        'Data_Hora': data_hora,
        'Categoria_Produto': categoria,
        'Nome_Produto': produto,
        'Quantidade': quantidade,
        'Preco_Unitario': preco_unitario,
        'Preco_Total': preco_total,
        'Metodo_Pagamento': metodo
    })

# --- Criar o DataFrame e Salvar ---
df_vendas = pd.DataFrame(dados)

# Salvar em um arquivo CSV
df_vendas.to_csv('pdv_vendas.csv', index=False, encoding='utf-8-sig')

print("Arquivo 'pdv_vendas.csv' gerado com sucesso!")
print(df_vendas.head())