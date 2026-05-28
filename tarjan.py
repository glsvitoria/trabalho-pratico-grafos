import pandas as pd
import numpy as np
import time
import sys

sys.setrecursionlimit(300000)

def tarjan_scc(G, vertices):
  index = 0
  df_index = {v: -1 for v in vertices}
  lowlink = {v: -1 for v in vertices}
  on_stack = {v: False for v in vertices}
  stack = []
  scc_list = []

  def strong_connect(v):
    nonlocal index
    df_index[v] = index
    lowlink[v] = index
    index += 1
    stack.append(v)
    on_stack[v] = True

    for w in G.get(v, []):
      if w in df_index:
        if df_index[w] == -1:
          strong_connect(w)
          lowlink[v] = min(lowlink[v], lowlink[w])
        elif on_stack[w]:
          lowlink[v] = min(lowlink[v], df_index[w])

    if lowlink[v] == df_index[v]:
      current_scc = []
      while True:
        w = stack.pop()
        on_stack[w] = False
        current_scc.append(w)
        if w == v:
          break
      scc_list.append(current_scc)

  for node in vertices:
    if df_index[node] == -1:
      strong_connect(node)
          
  return scc_list

if __name__ == "__main__":


  df = pd.read_csv('soc-sign-Slashdot081106.txt', 
                  sep=r'\s+', 
                  comment='#', 
                  names=['source', 'target', 'sign'])

  graph = df.groupby('source')['target'].apply(list).to_dict()
  all_nodes = set(df['source']).union(set(df['target']))

  tempos = []
  n_execucoes = 30
  todas_sccs = []

  print("Iniciando as 30 execuções do Algoritmo de Tarjan...")

  for i in range(n_execucoes):
    inicio = time.perf_counter()
    todas_sccs = tarjan_scc(graph, all_nodes)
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

  total_sccs = len(todas_sccs)
  tamanho_maior_scc = max(len(scc) for scc in todas_sccs) if todas_sccs else 0

  print(f"\n================ RESULTADOS DO TARJAN ================")
  print(f"Total de Componentes Fortemente Conexas (SCCs): {total_sccs}")
  print(f"Tamanho da Maior SCC (Componente Gigante): {tamanho_maior_scc} nós")
  print(f"------------------------------------------------------")
  print(f"Média de Tempo: {media:.5f}s")
  print(f"Desvio Padrão: {desvio_padrao:.5f}s")
  print(f"IC 95%: [{ic_inferior:.5f}s, {ic_superior:.5f}s]")
  print(f"======================================================")