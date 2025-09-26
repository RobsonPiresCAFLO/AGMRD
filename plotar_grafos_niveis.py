import networkx as nx
import matplotlib.pyplot as plt

# Função para calcular a posição dos nós de forma centralizada e organizada por níveis
def calcular_posicoes_centralizadas(arvore, niveis):
    pos = {}
    largura = 10  # Define a largura total do nível
    for nivel, nos in enumerate(niveis):
        y = -nivel  # A coordenada y é o nível (negativo para desenhar de cima para baixo)
        numero_de_nos = len(nos)
        x_dist = largura / (numero_de_nos + 1)
        x_posicoes = [(i + 1) * x_dist for i in range(numero_de_nos)]
        
        # Ordenar nós com base nos pais no nível superior
        if nivel > 0:
            posicao_pais = []
            for no in nos:
                for pai in niveis[nivel - 1]:
                    if arvore.has_edge(pai, no):
                        posicao_pais.append(pos[pai][0])
                        break
            nos = [no for _, no in sorted(zip(posicao_pais, nos))]
        
        for i, no in enumerate(nos):
            pos[no] = (x_posicoes[i], y)
    return pos

# Função para desenhar a árvore com posições centralizadas e destaque
def plotar_arvore_niveis_centralizada(agcmrd, niveis, nos_destacados=None, arestas_destacadas_uv=None, cor_aresta='orange', pesos=0, raio=400, texto="", fsize=8):
    # Criação do grafo
    arvore = nx.Graph()
    for u, v, w in agcmrd:
        arvore.add_edge(u, v, weight=w)    
    
    pos = calcular_posicoes_centralizadas(arvore, niveis)
    
    plt.figure(figsize=(15, 10))
    
    # Desenhar todos os nós e arestas
    nx.draw(arvore, pos, with_labels=True, node_color='lightblue', node_size=raio, font_size=fsize, font_weight='bold')
    if pesos:
        labels = nx.get_edge_attributes(arvore, 'weight')
        nx.draw_networkx_edge_labels(arvore, pos, edge_labels=labels)
    
    # Destacar nós e arestas
    if nos_destacados:
        nx.draw_networkx_nodes(arvore, pos, nodelist=nos_destacados, node_color='orange', node_size=raio)
    if arestas_destacadas_uv:
        nx.draw_networkx_edges(arvore, pos, edgelist=arestas_destacadas_uv, edge_color=cor_aresta, width=2)
    
    plt.title(f"Árvore Geradora Mínima com Diâmetro Restrito\n{texto}")
    plt.show()