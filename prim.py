import heapq
import pandas as pd
import time
import numpy as np

df = pd.read_csv('soc-sign-Slashdot081106.txt', 
  sep=r'\s+', 
  comment='#', 
  names=['source', 'target', 'sign'])

graph = df.groupby('source').apply(lambda x: list(zip(x['target'], x['sign']))).to_dict()

def prim(G, start):
    mst_edges = []
    visited = set()
    
    start_node = int(start) if isinstance(list(G.keys())[0], int) else start
    nodes = [(0, None, start_node)]
    
    while nodes:
        weight, parent, u = heapq.heappop(nodes)

        if u in visited:
            continue

        visited.add(u)
        
        if parent is not None:
            mst_edges.append((parent, u, weight))

        for v, w in G.get(u, []):
            if v not in visited:
                heapq.heappush(nodes, (w, u, v))

    return mst_edges

tempos = []
n_execucoes = 30

for i in range(n_execucoes):
  inicio = time.perf_counter()
  prim(graph, list(graph.keys())[0])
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
