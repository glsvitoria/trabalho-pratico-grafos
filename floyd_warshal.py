import pandas as pd
import numpy as np
import time

print("Carregando o dataset Slashdot...")
df = pd.read_csv('soc-sign-Slashdot081106.txt', 
                 sep=r'\s+', 
                 comment='#', 
                 names=['source', 'target', 'sign'])

N_VERTICES = 250
sub_nodes = sorted(list(set(df['source']).union(set(df['target'])))[:N_VERTICES])
node_map = {node: i for i, node in enumerate(sub_nodes)}

df_sub = df[df['source'].isin(sub_nodes) & df['target'].isin(sub_nodes)].copy()

def floyd_warshall(vertices, df_arestas, mapeamento):
    V = len(vertices)
    dist = np.full((V, V), np.inf)
    
    np.fill_diagonal(dist, 0)
    
    for _, row in df_arestas.iterrows():
        u = mapeamento[row['source']]
        v = mapeamento[row['target']]
        dist[u][v] = 1
        
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    
    return dist

tempos = []
n_execucoes = 1
matriz_final = None

print(f"Iniciando as 30 execuções do Floyd-Warshall (Subgrafo V = {N_VERTICES})...")

for i in range(n_execucoes):
  inicio = time.perf_counter()
  matriz_final = floyd_warshall(sub_nodes, df_sub, node_map)
  fim = time.perf_counter()
  
  tempos.append(fim - inicio)
  print(f"Execução {i+1:02d}/30 concluída em {fim - inicio:.4f}s")

media = np.mean(tempos)
desvio_padrao = np.std(tempos, ddof=1)
n = len(tempos)

z_critico = 1.96
erro_padrao = desvio_padrao / np.sqrt(n)
margem_erro = z_critico * erro_padrao

ic_inferior = media - margem_erro
ic_superior = media + margem_erro

caminhos_validos = matriz_final[(matriz_final > 0) & (matriz_final != np.inf)]

caminho_medio_L = np.mean(caminhos_validos) if len(caminhos_validos) > 0 else 0

print(f"\n================ RESULTADOS FLOYD-WARSHALL ================")
print(f"Dimensão da Matriz Processada: {N_VERTICES}x{N_VERTICES}")
print(f"-----------------------------------------------------------")
print(f"Média de Tempo: {media:.5f}s")
print(f"Desvio Padrão: {desvio_padrao:.5f}s")
print(f"IC 95%: [{ic_inferior:.5f}s, {ic_superior:.5f}s]")
print(f"Caminho Mínimo Médio (L) da subrede: {caminho_medio_L:.4f}")
print(f"Total de pares de nós conectados na subrede: {len(caminhos_validos)}")
print(f"===========================================================")