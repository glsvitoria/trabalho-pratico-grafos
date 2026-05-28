import pandas as pd
import numpy as np
import time
import sys
from tarjan import tarjan_scc

sys.setrecursionlimit(200000)

df = pd.read_csv('soc-sign-Slashdot081106.txt', 
                 sep=r'\s+', 
                 comment='#', 
                 names=['source', 'target', 'sign'])

graph = df.groupby('source')['target'].apply(list).to_dict()
all_nodes = set(df['source']).union(set(df['target']))

def verificar_eulerianidade_direcionado(df, G, vertices):
  out_degree = df['source'].value_counts()
  in_degree = df['target'].value_counts()
  graus = pd.DataFrame({'in': in_degree, 'out': out_degree}).fillna(0)
  
  condicao_graus = (graus['in'] == graus['out']).all()

  lista_sccs = tarjan_scc(G, vertices)

  condicao_conexo = (len(lista_sccs) == 1)
  
  if condicao_graus and condicao_conexo:
    return "Euleriano (Circuito)"
  else:
    return "Não Euleriano"

tempos = []
n_execucoes = 30
resultado_final = ""

for i in range(n_execucoes):
  inicio = time.perf_counter()
  resultado_final = verificar_eulerianidade_direcionado(df, graph, all_nodes)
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

print(f"--- RESULTADOS DA VERIFICAÇÃO DE EULERIANIDADE ---")
print(f"Veredito do Grafo: {resultado_final}")
print(f"Média de Tempo: {media:.5f}s")
print(f"Desvio Padrão: {desvio_padrao:.5f}s")
print(f"IC 95%: [{ic_inferior:.5f}s, {ic_superior:.5f}s]")