import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# --- Configurações da Simulação ---
DURACAO_DIAS = 7
INTERVALO_MINUTOS = 15
NOME_ARQUIVO_CSV = 'smart_office_data.csv'

# Definir o início do período de simulação
data_inicio = datetime(2025, 10, 1, 8, 0, 0) # Começa na quarta-feira às 8:00
num_registros = DURACAO_DIAS * 24 * 60 // INTERVALO_MINUTOS

# Lista para armazenar todos os registros de dados
dados_simulados = []

# --- Lógica de Simulação de Sensores ---

for i in range(num_registros):
    timestamp = data_inicio + timedelta(minutes=i * INTERVALO_MINUTOS)
    
    hora = timestamp.hour
    dia_semana = timestamp.weekday() # 0=Segunda, 6=Domingo
    
    # 1. Simulação de TEMPERATURA (Lógica: Mais frio à noite)
    
    # Valores base
    temp_base = 24.0 # Temperatura ideal de escritório
    
    if 0 <= hora < 7: # Madrugada e manhã cedo: mais frio
        temp_base = 21.0
    elif 7 <= hora < 18: # Horário comercial: quente
        temp_base = 24.5
    else: # Noite: resfriamento
        temp_base = 23.0
        
    # Adicionar ruído aleatório (numpy)
    temperatura = np.round(temp_base + np.random.normal(0, 0.5), 2)
    
    # 2. Simulação de LUMINOSIDADE (Lógica: Zero à noite, picos durante o dia)
    
    if 0 <= hora < 6 or 20 <= hora <= 23: # Noite: Luzes desligadas
        luminosidade = np.random.randint(0, 10) # 0 lux (muito baixa/zero)
    elif 6 <= hora < 9 or 18 <= hora < 20: # Manhã/Fim de expediente: Média
        luminosidade = np.random.randint(200, 400)
    else: # Horário de pico (Dia): Alta (lux)
        luminosidade = np.random.randint(500, 800) 
        
    # 3. Simulação de OCUPAÇÃO (Booleano: 1=Ocupado, 0=Livre. Lógica: Maior em horário comercial, menor fim de semana)
    
    ocupacao_chance = 0.0 # Probabilidade base de estar ocupado
    
    if dia_semana < 5: # Segunda a Sexta
        if 9 <= hora < 12 or 14 <= hora < 17: # Horário comercial de pico
            ocupacao_chance = 0.85
        elif 7 <= hora < 9 or 12 <= hora < 14 or 17 <= hora < 19: # Início/Almoço/Fim
            ocupacao_chance = 0.50
        else:
            ocupacao_chance = 0.05 # Fora de hora
    else: # Sábado e Domingo
        ocupacao_chance = 0.02 # Muito baixa chance
        
    # Gera 1 (ocupado) se o número aleatório for menor que a chance
    ocupacao = 1 if random.random() < ocupacao_chance else 0
    
    
    # --- Adicionar dados ao array ---
    
    # Assumindo 3 sensores (um de cada tipo) em um único ambiente/zona (sensor_id=1)
    sensor_id = 1 
    
    dados_simulados.append({
        'timestamp': timestamp,
        'sensor_id': sensor_id,
        'tipo_sensor': 'temperatura',
        'valor_medido': temperatura
    })
    
    dados_simulados.append({
        'timestamp': timestamp,
        'sensor_id': sensor_id,
        'tipo_sensor': 'luminosidade',
        'valor_medido': luminosidade
    })
    
    dados_simulados.append({
        'timestamp': timestamp,
        'sensor_id': sensor_id,
        'tipo_sensor': 'ocupacao',
        'valor_medido': ocupacao
    })

# --- Geração e Salvamento do CSV ---

df = pd.DataFrame(dados_simulados)

# Organizar as colunas para o formato final
df = df[['timestamp', 'sensor_id', 'tipo_sensor', 'valor_medido']]

# Salvar o DataFrame em um arquivo CSV
df.to_csv(NOME_ARQUIVO_CSV, index=False)

print(f"Simulação concluída!")
print(f"Total de registros: {len(df)}")
print(f"Arquivo de saída gerado: {NOME_ARQUIVO_CSV}")
