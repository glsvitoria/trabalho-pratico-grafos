
import pandas as pd
import time
import numpy as np

df = pd.read_csv('soc-sign-Slashdot081106.txt', 
  sep=r'\s+', 
  comment='#', 
  names=['source', 'target', 'sign'])

graph = df.groupby('source')['target'].apply(list).to_dict()

all_nodes = set(df['source']).union(set(df['target']))
for node in all_nodes:
  if node not in graph:
    graph[node] = []


print(f"Dicionário preparado com {len(graph)} nós.")

def dfs_slashdot(graph):
  visited = set()

  time_nos = 0
  time_arestas = 0
  
  tree_edges = []
  return_edges = []

  for node in sorted(graph.keys()):
    if node not in visited:
      visited.add(node)
      time_nos += 1
      
      for v in graph.get(node, []):
        time_arestas += 1
        if v not in visited:
          tree_edges.append((node, v))
        else:
          return_edges.append((node, v))

  time = time_nos + time_arestas
                  
  return visited, tree_edges, return_edges, time

tempos = []
n_execucoes = 30

for i in range(n_execucoes):
  inicio = time.perf_counter()
  dfs_slashdot(graph) 
  fim = time.perf_counter()
  
  tempos.append(fim - inicio)

media = np.mean(tempos)
desvio_padrao = np.std(tempos, ddof=1)
n = len(tempos)

z_critico = 1.96
erro_padrao = desvio_padrao / np.sqrt(n)
margem_erro = z_critico * erro_padrao

ic_inferior = media - margem_erro
ic_superior = media + margem_erro

print(f"Média: {media:.5f}s")
print(f"Desvio Padrão: {desvio_padrao:.5f}s")
print(f"IC 95%: [{ic_inferior:.5f}s, {ic_superior:.5f}s]")