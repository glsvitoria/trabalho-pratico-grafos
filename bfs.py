
import pandas as pd
import time
import numpy as np
from collections import deque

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

def bfs_slashdot(graph):
  visited = set()
  tree_edges = []
  return_edges = []
  
  time_nos = 0
  time_arestas = 0

  for start_node in sorted(graph.keys()):
    if start_node not in visited:
      queue = deque([start_node])
      visited.add(start_node)
      time_nos += 1
      
      while queue:
        u = queue.popleft()
        
        for v in graph.get(u, []):
          time_arestas += 1
          if v not in visited:
            visited.add(v)
            time_nos += 1 
            tree_edges.append((u, v))
            queue.append(v)
          else:
            return_edges.append((u, v))

  total_time = time_nos + time_arestas
  return visited, tree_edges, return_edges, total_time

def sorted_neighbors(G, u):
  try:
    return sorted(G.neighbors(u))
  except TypeError:
    return list(G.neighbors(u))

tempos = []
n_execucoes = 30

for i in range(n_execucoes):
  inicio = time.perf_counter()
  bfs_slashdot(graph) 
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