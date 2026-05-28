import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt
import random

print("Iniciando carregamento das bibliotecas...")

try:
  print("Lendo o arquivo Slashdot...")
  df = pd.read_csv('soc-sign-Slashdot081106.txt', sep=r'\s+', comment='#', 
                    names=['source', 'target', 'sign'], engine='python')

  G = nx.from_pandas_edgelist(df, 'source', 'target', edge_attr='sign', 
                              create_using=nx.DiGraph())

  print(f"Sucesso! Nós: {G.number_of_nodes()} | Arestas: {G.number_of_edges()}")

  print("\n--- Analisando Graus e Densidade ---")
  graus = [d for n, d in G.degree()]
  print(f"Grau Máximo: {max(graus)}")
  print(f"Grau Mínimo: {min(graus)}")
  print(f"Grau Médio: {sum(graus)/len(graus):.2f}")
  print(f"Densidade do Grafo: {nx.density(G):.6f}")

  print("\n--- Analisando Estrutura de Comunidades ---")
  comp_fracas = list(nx.weakly_connected_components(G))
  print(f"Número de componentes conexas: {len(comp_fracas)}")
  
  maior_comp_nodos = max(comp_fracas, key=len)
  print(f"Tamanho da maior componente: {len(maior_comp_nodos)} nós")
  
  coef_cluster = nx.average_clustering(G)
  print(f"Coeficiente de clusterização médio: {coef_cluster:.4f}")

  print("\n--- Analisando Distâncias (Aproximações) ---")
  
  G_un = G.to_undirected()
  
  maior_comp = max(nx.connected_components(G_un), key=len)
  G_sub = G_un.subgraph(maior_comp)
  
  print(f"Calculando em cima da maior componente ({len(maior_comp)} nós)...")

  diametro_aprox = nx.approximation.diameter(G_sub)
  print(f"Diâmetro (aproximado): {diametro_aprox}")

  print("Calculando comprimento médio (amostragem de 500 nós)...")

  amostra_nodos = random.sample(list(G_sub.nodes()), 500)
  G_amostra = G_sub.subgraph(amostra_nodos)
  
  maior_comp_amostra = max(nx.connected_components(G_amostra.to_undirected()), key=len)
  G_final = G_amostra.subgraph(maior_comp_amostra)
  
  caminho_medio_aprox = nx.average_shortest_path_length(G_final)
  print(f"Comprimento médio dos caminhos (aproximado): {caminho_medio_aprox:.2f}")
  
  print(f"Raio (estimado): {diametro_aprox // 2}")

  print("\n--- Gerando Visualizações ---")
  print("Salvando amostra visual...")
  sample_nodes = random.sample(list(G.nodes()), 500) 
  sub = G.subgraph(sample_nodes)
  plt.figure(figsize=(10, 10))
  nx.draw(sub, node_size=15, edge_color='gray', alpha=0.4, node_color='blue')
  plt.savefig('visualizacao_slashdot.png')
  
  print("Processo finalizado! Cheque os valores acima para preencher sua tabela.")

except Exception as e:
  print(f"\nOcorreu um erro: {e}")

except KeyboardInterrupt:
  print("\nVocê interrompeu a execução do programa.")