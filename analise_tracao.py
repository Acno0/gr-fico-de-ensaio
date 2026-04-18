import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

# ==============================
# FUNÇÕES
# ==============================

def calcular_tensao_deformacao(forca, alongamento, area_inicial, comprimento_inicial):
    tensao = np.array(forca) / area_inicial
    deformacao = np.array(alongamento) / comprimento_inicial
    return tensao, deformacao


def plotar_curva_tensao_deformacao(tensao, deformacao, material_nome="Material"):
    plt.figure(figsize=(10, 6))
    plt.plot(deformacao, tensao, marker='o', linestyle='-')
    
    plt.title(f'Curva Tensão-Deformação: {material_nome}')
    plt.xlabel('Deformação (ε)')
    plt.ylabel('Tensão (MPa)')
    plt.grid(True)
    
    plt.savefig('curva_tensao_deformacao.png', dpi=300)
    print("Gráfico salvo como: curva_tensao_deformacao.png")
    
    plt.show()


# ==============================
# CONFIGURAÇÃO DO CAMINHO
# ==============================

# 👉 COLOQUE AQUI O CAMINHO DA SUA PASTA
pasta_dados = r"C:\Users\olive\OneDrive\Documentos\materiais"

arquivo = "resultados_ensaio.csv"
caminho_arquivo = os.path.join(pasta_dados, arquivo)

# ==============================
# VERIFICAÇÃO
# ==============================

if not os.path.exists(caminho_arquivo):
    print("❌ Arquivo não encontrado em:")
    print(caminho_arquivo)
    exit()

# ==============================
# LEITURA DOS DADOS
# ==============================

df = pd.read_csv(caminho_arquivo)

# ⚠️ nomes das colunas devem bater com o CSV
forca = df['Força (N)']
alongamento = df['Alongamento (mm)']

# ==============================
# PARÂMETROS DO CORPO DE PROVA
# ==============================

largura = 4.0      # mm
espessura = 2.0    # mm
area_inicial = largura * espessura
comprimento_inicial = 50.0  # mm

# ==============================
# CÁLCULOS
# ==============================

tensao, deformacao = calcular_tensao_deformacao(
    forca,
    alongamento,
    area_inicial,
    comprimento_inicial
)

# Adicionar ao DataFrame
df['Tensão (MPa)'] = tensao
df['Deformação'] = deformacao

# ==============================
# SALVAR RESULTADO
# ==============================

saida = os.path.join(pasta_dados, "resultado_processado.csv")
df.to_csv(saida, index=False)

print("✅ Dados processados salvos em:")
print(saida)

# ==============================
# GERAR GRÁFICO
# ==============================

plotar_curva_tensao_deformacao(tensao, deformacao, material_nome="Ensaio de Tração")