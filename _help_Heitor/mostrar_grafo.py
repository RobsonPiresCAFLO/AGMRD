import networkx as nx
from ler_grafo import transformar_em_string
import matplotlib.pyplot as plt
from ler_grafo import adicionar_pesos_ao_grafo, agrupar_nos_por_profundidade
from RGH import grafo
#from main import a, b
from main import opt_1

# Função para calcular a posição dos nós de forma centralizada e organizada por níveis
def calcular_posicoes_centralizadas(arvore, niveis):
    pos = {}
    largura = 10  # Define a largura total do nível
    for nivel, nos in enumerate(niveis):
        y = -nivel  # A coordenada y é o nível (negativo para desenhar de cima para baixo)
        num_nos = len(nos)
        x_dist = largura / (num_nos + 1)
        x_posicoes = [(i + 1) * x_dist for i in range(num_nos)]
        
        # Ordenar nós com base nos pais no nível superior
        if nivel > 0:
            posicao_pais = []
            for n in nos:
                for pai in niveis[nivel - 1]:
                    if arvore.has_edge(pai, n):
                        posicao_pais.append(pos[pai][0])
                        break
            nos = [n for _, n in sorted(zip(posicao_pais, nos))]
        
        for i, n in enumerate(nos):
            pos[n] = (x_posicoes[i], y)
    return pos

# Função para desenhar a árvore com posições centralizadas
def plotar_arvore_niveis_centralizada(arvore_uvw, niveis, pesos=0, raio=400, texto="", fsize=8):
    # Criação do grafo
    arvore = nx.Graph()
    for u, v, w in arvore_uvw:
        arvore.add_edge(u, v, weight=w)
    pos = calcular_posicoes_centralizadas(arvore, niveis)
    plt.figure(figsize=(15, 10))
    nx.draw(arvore, pos, with_labels=True, node_color='lightblue', node_size=raio, font_size=fsize, font_weight='bold')
    if pesos:
        labels = nx.get_edge_attributes(arvore, 'weight')
        nx.draw_networkx_edge_labels(arvore, pos, edge_labels=labels)
    plt.title(f"Árvore Geradora de Custo Mínimo com Diâmetro Restrito\n{texto}")
    plt.show()

a = [(6, 4, 0.699382), (4, 29, 0.367074), (4, 28, 0.345731), (4, 48, 0.10563), (4, 31, 0.151898), (6, 2, 0.298233), (4, 22, 0.153886), (6, 0, 0.0894973), (4, 21, 0.098659), (6, 39, 0.508262), (4, 23, 0.527484), (6, 9, 0.177309), (4, 38, 0.223162), (4, 24, 0.0822389), (4, 44, 0.271101), (6, 26, 0.432518), (6, 49, 0.206014), (4, 13, 0.10708), (6, 33, 0.0573695), (4, 35, 0.379808), (4, 45, 0.227494), (4, 36, 0.232277), (4, 46, 0.151915), (4, 43, 0.208687), (6, 34, 0.152563), (39, 18, 0.13801), (45, 8, 0.0163128), (2, 1, 0.183003), (39, 42, 0.167648), (35, 25, 0.122742), (23, 40, 0.0457005), (38, 41, 0.0704447), (26, 11, 0.173722), (31, 7, 0.0691894), (39, 12, 0.0951326), (29, 19, 0.163547), (23, 15, 0.119728), (45, 37, 0.0715509), (23, 14, 0.115442), (28, 32, 0.0759231), (45, 47, 0.101509), (39, 3, 0.0586336), (44, 30, 0.0759666), (44, 27, 0.0393914), (2, 17, 0.0694376), (28, 16, 0.11115), (36, 10, 0.0817079), (2, 20, 0.0555236), (35, 5, 0.0598944)]
b = [[6, 4], [29, 28, 48, 31, 2, 22, 0, 21, 39, 23, 9, 38, 24, 44, 26, 49, 13, 33, 35, 45, 36, 46, 43, 34], [18, 8, 1, 42, 25, 40, 41, 11, 7, 12, 19, 15, 37, 14, 32, 47, 3, 30, 27, 17, 16, 10, 20, 5]]
'''
max_node = max(max(sublist) for sublist in b)  # Encontrar o maior nó em todas as sublistas
p = [-1] * (max_node + 1)  # Inicializar a lista p com -1

for depth, sublist in enumerate(b):
    for node in sublist:
        p[node] = depth

sol = [(x[0], x[1]) for x in a]
a, b = opt_1(sol, p)

#plotar_arvore_niveis_centralizada(a, b, 1)
#grafo, valor_diametro = ler_grafo(arquivo)

#arvore = adicionar_pesos_ao_grafo(a, grafo)
#profundidade = agrupar_nos_por_profundidade(b)


#plotar_arvore_niveis_centralizada(arvore, profundidade, 1)
'''