import networkx as nx
import matplotlib.pyplot as plt
import sys
from collections import defaultdict
from heapq import heappop, heappush
import random  # Para sortear o vértice incial...
from operator import itemgetter # Lib. usada para ordenar vetores...
import time
import io

from datetime import datetime

# CORES NO PROMPT NO PRINT...
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
RESET = "\033[0m"

 
## ==================================================================================================================================

def mostra_grafo_3_camadas(matriz_pesos, backbone=[], lista_uv_AG=[], nos_destacados=[], texto="", nome_arquivo_salvar=""):
    
    # Criando um grafo completo com base na matriz de pesos
    grafo_completo = nx.Graph()
    for i in range(len(matriz_pesos)):
        for j in range(i + 1, len(matriz_pesos[i])):
            if matriz_pesos[i][j] > 0:
                grafo_completo.add_edge(i, j, weight=matriz_pesos[i][j])

    # Criando um grafo com base na matriz de pesos
    grafo = nx.Graph()
    for i in range(len(matriz_pesos)):
        for j in range(i + 1, len(matriz_pesos[i])):
            if matriz_pesos[i][j] > 0:
                grafo.add_edge(i, j, weight=matriz_pesos[i][j])

    # Lista de arestas a serem destacadas em azul (backbone)
    

    # Obtendo uma árvore geradora
    # arvore_geradora = nx.minimum_spanning_tree(grafo)
    arvore_geradora = lista_uv_AG

    # Obtendo o layout circular do grafo
    layout = nx.circular_layout(grafo_completo)

    # Desenhando o grafo completo (arestas em cinza claro)
    # nx.draw_networkx_edges(grafo_completo, layout, edgelist=grafo_completo.edges(), edge_color='lightgray', width=1)
    nx.draw_networkx_edges(grafo_completo, layout, edgelist=grafo_completo.edges(), edge_color='#eee', width=1)

    # Desenhando a árvore geradora (arestas em vermelho)
    nx.draw_networkx_edges(grafo_completo, layout, edgelist=arvore_geradora, edge_color='red', width=1)

    # Desenhando o backbone (algumas arestas em azul)
    nx.draw_networkx_edges(grafo_completo, layout, edgelist=backbone, edge_color='blue', width=1)

    # Desenhando nós e rótulos
    nx.draw_networkx_nodes(grafo_completo, layout, node_color='skyblue', node_size=120)
    nx.draw_networkx_labels(grafo_completo, layout, font_size=9, font_color="black", font_weight="bold")

    # Adicionando os pesos das arestas
    pesos = {(i, j): grafo_completo[i][j]['weight'] for i, j in grafo_completo.edges()}
    nx.draw_networkx_edge_labels(grafo_completo, layout, font_size=6, edge_labels=pesos)

    # Destacando dois nós em cor diferente
    nx.draw_networkx_nodes(grafo_completo, layout, nodelist=nos_destacados, node_color='yellow', node_size=120)


    # Adicione texto na figura usando coordenadas de figura
    if texto != "":        
        coordenadas_figura = (0.5, 0.95)  # Coordenadas de figura (x, y)
        coordenadas_rodape = (0.5, 0.09)  # Coordenadas de figura (x, y)
        plt.figtext(*coordenadas_figura, texto, ha='center', va='center', fontsize=10, color='#222')
        if lista_uv_AG:
            plt.figtext(*coordenadas_rodape, f"Árvore Geradora: {lista_uv_AG}", ha='center', va='center', fontsize=9, color='#444')

    
    # Salve a figura em alta resolução
    if nome_arquivo_salvar != "":
        dir = "output/"
        # plt.show()
        plt.savefig(f"{dir}{nome_arquivo_salvar}.png", format="png", dpi=300)

    # Exibindo o gráfico
    plt.axis('off')
    plt.show()


## ==================================================================================================================================


def mostra_arvore_3_camadas(lista_uvw, arestas_destacadas_uvw=0, nodos_destacados=0, nodos_destacados_2=0, display=0):
    G = nx.Graph()

    lista_de_arestas = lista_uvw.copy()
    lista_de_arestas_destacadas = arestas_destacadas_uvw.copy()
    # nodos_destacados = nos_destacados  # Nós correspondentes a serem destacados
    # nodos_destacados_2 = [36, 12]  # Outros nós a serem destacados
    if not arestas_destacadas_uvw == 0:
        for aresta in lista_de_arestas + lista_de_arestas_destacadas:
            i, j, peso = aresta
            G.add_edge(i, j, weight=peso)

    if not nodos_destacados == 0:
        cores_nodos = ['skyblue' if node not in nodos_destacados and node not in nodos_destacados_2 else 'red' if node in nodos_destacados_2 else 'lime' for node in G.nodes()]
        cores_arestas = ['black' if edge not in lista_de_arestas_destacadas else 'red' for edge in G.edges()]



    # Definir layout do grafo
    pos = nx.spring_layout(G)
    # pos = nx.spring_layout(G, k=0.1)
    # pos = nx.circular_layout(G)
    # pos = nx.random_layout(G)
    # pos = nx.shell_layout(G)
    # pos = nx.spectral_layout(G)

    nx.draw_networkx_nodes(G, pos, node_color=cores_nodos, node_size=125)
    nx.draw_networkx_edges(G, pos, edge_color=cores_arestas)
    # nx.draw_networkx_edges(G, pos, edge_color='red', width=2)

    nx.draw_networkx_labels(G, pos, font_color='black', font_size=8)

    if display:
        edge_labels = {(i, j): G[i][j]['weight'] for i, j in G.edges()}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    # Ajustar a resolução da figura
    plt.savefig("graph.png", dpi=300)  # dpi é a resolução em pontos por polegada (dots per inch)


    # Exibir o grafo
    plt.axis('off')
    plt.show()

## ==================================================================================================================================    

def mostra_arvore_e_diametro(lista_uv):
    # Cria um grafo não direcionado
    arvore = nx.Graph()

    # Adiciona as arestas ao grafo
    arvore.add_edges_from(lista_uv)
    
    # Calcula o diâmetro de uma ávore qualquer
    diametro = nx.diameter(arvore)
    print("Diâmetro desta árvore:", diametro)

    # Desenha o grafo
    posicao = nx.spring_layout(arvore)
    nx.draw(arvore, pos=posicao, with_labels=True, node_size=150, node_color='skyblue', font_size=8, font_color='black', font_weight='bold', edge_color='gray', width=1)

    # Exibe o plot
    plt.show()
    
    return diametro

## ==================================================================================================================================
def mostra_arvore_diametro_e_custo(lista_uvw, mostrar_pesos=True, show=1, arquivo=0):
    # Cria um grafo não direcionado
    arvore = nx.Graph()
    custo_arvore = 0

    # Adiciona as arestas ao grafo
    arvore.add_weighted_edges_from(lista_uvw)

    # Cria um dicionário de rótulos para os pesos das arestas
    rotulos = {(u, v): peso for u, v, peso in arvore.edges(data='weight')}
    
    for peso_aresta in lista_uvw:
        custo_arvore+=peso_aresta[2]
    
    # Calcula o diâmetro de uma ávore qualquer
    diametro = nx.diameter(arvore)
    print("Diâmetro da árvore:", diametro)
    print("Custo da árvore:", custo_arvore,"\n")
    

    # Ajustar o tamanho da figura e o DPI
    plt.figure(figsize=(6, 4), dpi=150)


    # Desenha o grafo
    posicao = nx.spring_layout(arvore)
    nx.draw(arvore, pos=posicao, with_labels=True, node_size=100, node_color='skyblue', font_size=8, font_color='black', font_weight='bold', edge_color='gray', width=1)
    if mostrar_pesos: nx.draw_networkx_edge_labels(arvore, posicao, edge_labels=rotulos, font_color='black', font_size=8)

        
    # Ativar anti-aliasing
    # plt.rc('text', usetex=True)

    if show:
        # Exibe o plot
        plt.show()
    
    if arquivo:        
        # Salvar o gráfico como um arquivo JPG ou PNG
        plt.savefig(f"output\{arquivo}-D-{diametro}-C-{custo_arvore:04f}.jpg")  # ou 'meu_grafico.png'
    
    return diametro, custo_arvore

## ==================================================================================================================================

def plotar_grafo_niveis(lista_nos_niveis, lista_arestas, mostra_arestas=0):
    # Criar um grafo não direcionado
    G = nx.Graph()

    # Calcular a altura entre os níveis
    altura_entre_niveis = 2.0

    # Definir a largura disponível para os nós
    largura_disponivel = 12.0

    # Inverter a ordem dos nós em cada nível
    lista_nos_niveis = lista_nos_niveis[::-1]

    # Adicionar nós e calcular posições
    pos = {}
    y_pos = 0.0
    for nivel, nos in enumerate(lista_nos_niveis):
        numero_nos_nivel = len(nos)
        largura_nivel = (numero_nos_nivel - 1) * 0.5  # Calcular a largura total ocupada pelos nós
        inicio_x = -largura_nivel  # Posição x do primeiro nó do nível
        for i, no in enumerate(nos):
            pos[no] = (inicio_x + i, y_pos)  # Calcular a posição x do nó
        y_pos += altura_entre_niveis

    # Adicionar arestas ao grafo
    G.add_weighted_edges_from(lista_arestas)

    # Plotar o grafo com rótulos de aresta
    labels = {(u, v): w for (u, v, w) in lista_arestas}
    nx.draw(G, pos, with_labels=True, node_size=300, node_color='skyblue', font_size=7, font_weight='bold', edge_color='gray', width=1.0)
    if mostra_arestas:
        nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_color='red', font_size=10)
    plt.figure(figsize=(16, 9))
    plt.show()


## ==================================================================================================================================

# Parâmetrso da função mostra_grafo
# 1*- Matriz_pesos (Obrigatório)
# 2 - arestas_agm=0, (Opcional: Lista (u, v, w) das arestas da Árvore Geradora)
# 3 - D ="" (Opcional: Diâmetro do Grafo - Quantidade de arestas no marior caminho)
# 4 - custo="", (Opcional: Custo do Diâmetro)
# 5 - custoarvore=0, (Opcional: custo da Árvore Geradora)
# 6 - filename="grafo" (Opcional: Nome do arquivo de imagem do grafo)
# 7 - file="grafo" (Opcional: Nome do arquivo de imagem do grafo)
# 8 - Show ou não" (Apresentar na tela ou não o grafo)
def mostrar_grafo(matriz_pesos, lista_ag_uv=0, D=0,custo=0, custoAG=0, filename="grafo", salvar=0, show=False):    
    # Criação do grafo
    G = nx.Graph()    
    num_vertices = len(matriz_pesos)
    # Adiciona as arestas e os pesos ao grafo
    for i in range(num_vertices+1):
        for j in range(i, num_vertices):
            peso = matriz_pesos[i][j]
            if peso != 0:
                G.add_edge(i, j, weight=peso)

    # Cria um dicionário de rótulos para os pesos das arestas
    rotulos = {(u, v): peso for u, v, peso in G.edges(data='weight')}

    # Cria uma lista de arestas da AGM
    if lista_ag_uv != 0:
        lista_ag_uv_formatadas = []
        for u, v in lista_ag_uv:
            if (u, v) in G.edges():
                lista_ag_uv_formatadas.append((u, v))
            elif (v, u) in G.edges():
                lista_ag_uv_formatadas.append((v, u))

    # Posicionamento dos vértices no layout do grafo
    pos = nx.spring_layout(G)
    
    # largura_px = 1920
    # altura_px = 1080

    # # Número arredondado para inteiro... 
    # l_pol = round(largura_px / 600)
    # a_pol = round(altura_px / 480)

    # Ajuste o tamanho da figura
    # plt.figure(figsize=(l_pol, a_pol), dpi=300)

    # Desenha o grafo com os rótulos das arestas
    nx.draw_networkx(G, pos, with_labels=True, node_color='#a7cdfa', node_size=90, font_size=8, edge_color='#ddd',width=0.5)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=rotulos, font_color='black', font_size=5)
    
    # Destaca as arestas da AGM em vermelho
    if lista_ag_uv != 0:
        nx.draw_networkx_edges(G, pos, edgelist=lista_ag_uv_formatadas, edge_color='red', width=0.5)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=rotulos, font_color='black', font_size=5)

    # Adicione texto na figura usando coordenadas de figura
    if custo != 0:
        texto = f"{filename}   -  Nº de Vértices: {num_vertices}  -  Diâmetro: {D}  -  Custo do Backbone: {custo}  -  Custo da Árvore Geradora: {custoAG}"
        coordenadas_figura = (0.5, 0.9)  # Coordenadas de figura (x, y)
        coordenadas_rodape = (0.5, 0.09)  # Coordenadas de figura (x, y)
        plt.figtext(*coordenadas_figura, texto, ha='center', va='center', fontsize=7, color='#008')
        plt.figtext(*coordenadas_rodape, f"Árvore Geradora: {lista_ag_uv}", ha='center', va='center', fontsize=6, color='#444')

    # Salve a figura em alta resolução
    if salvar:
        dir = "output/"
        plt.savefig(f"{dir}{filename}.png", format="png", dpi=300)
    
    # Exibe o grafo
    if show:
        plt.show()


## ==================================================================================================================================

def mostrar_grafo_uvw(lista_uvw, mostrar_pesos=0):
    # Criar um grafo
    arestas = lista_uvw.copy()
    custo = 0
    grafo = nx.Graph()

    # Adicionar as arestas com pesos
    for aresta in arestas:
        no1, no2, peso = aresta
        grafo.add_edge(no1, no2, weight=peso)
        custo+=peso

    # Plotar o grafo
    pos = nx.spring_layout(grafo, k=0.2)  # Ajustando o parâmetro k para espaçar mais os nós
    edges = grafo.edges()
    weights = [grafo[u][v]['weight'] for u,v in edges]

    # Desenhar nós
    nx.draw_networkx_nodes(grafo, pos, node_size=100, node_color='skyblue', alpha=0.7)

    # Desenhar arestas
    nx.draw_networkx_edges(grafo, pos, width=1, alpha=0.75, edge_color='black')

    # Desenhar rótulos dos nós
    nx.draw_networkx_labels(grafo, pos, font_size=8, font_family='sans-serif')

    if mostrar_pesos: # Desenhar rótulos das arestas
        labels = nx.get_edge_attributes(grafo, 'weight')
        nx.draw_networkx_edge_labels(grafo, pos, edge_labels=labels, font_size=7)

    plt.axis('off')
    plt.show()    
    return custo, len(arestas)

## ==================================================================================================================================

# CONVERTE GRAFO EM FORMATO NX OBJECT EM MATRIZ DE PESOS...
import numpy as np
def converte_lista_em_matriz(grafo_nx):    
    # Obtemos a ordem dos nós no grafo_nx
    nodos = sorted(grafo_nx.nodes())

    # Inicializa a matriz com zeros
    matriz_pesos = np.zeros((len(nodos), len(nodos)))

    # Preenche a matriz com os pesos das arestas
    for i, j, dados in grafo_nx.edges(data=True):
        matriz_pesos[nodos.index(i)][nodos.index(j)] = dados['weight']
        matriz_pesos[nodos.index(j)][nodos.index(i)] = dados['weight']

    # Exibe a matriz de pesos
    # print("Matriz de Pesos:")
    # print(matriz_pesos)
    return matriz_pesos

## ==================================================================================================================================
# Lê arquivo em formato de lista de arestas (u, v, w) --- Ex: [(0, 1, 4.5), (1, 2, 0.88)...]
def ler_grafo_de_arquivo_lista_uvw(nome_arquivo_lista_uvw, display=0):
    # Cria um grafo não-direcionado
    lista_uvw = []
    grafo_nx_obj = nx.Graph()

    # Lê o arquivo linha por linha
    with open(nome_arquivo_lista_uvw, 'r', newline='') as arquivo:
        conteudo = arquivo.read()
        linhas = conteudo.splitlines()
        for n, linha in enumerate(linhas):
            if linha == "END":
                break
            else:
                if n > 5:
                    dados_linha = linha.split("\t")
                    #print(dados_linha)
                    i, j , peso = dados_linha
                    i = int(i)
                    j = int(j)
                    peso = float(peso)
                    grafo_nx_obj.add_edge(i, j, weight=peso)
                    lista_uvw.append((i, j, peso))
                else:
                    # print(linha)
                    # Dividir a string em partes usando '\t' como delimitador
                    partes = linha.split("\t")
                    if display: 
                        print(linha)
                    if "NODES" in partes[0]:
                        NODES = int(partes[2])
                    # elif "ARCS" in partes[0]:                        
                    #     ARCS = partes[2]
                    elif "DIAM" in partes[0]:                        
                        DIAMETER = int(partes[1])
    MATRIX = converte_lista_em_matriz(grafo_nx_obj)
    return MATRIX, lista_uvw, NODES, DIAMETER 



## ==================================================================================================================================
# Gerar grafos completos K com pesos nas arestas aleatórios
def gerar_grafo_completo(num_vertices, p_min, p_max, arquivo=0):
    i = 0
    j = 0
    matriz = []
    for i in range(0, num_vertices):
        linha = []
        for j in range (0, num_vertices):
            if i == j:
                peso = 0
            else:
                peso = random.randint(p_min, p_max)
            linha.append(peso)
        matriz.append(linha)
    # AJUSTANDO Aij = Aji
    for i in range(0, num_vertices):
        for j in range(0, num_vertices):
            if matriz[i][j] != matriz[j][i]:
                matriz[j][i] = matriz[i][j]
    if arquivo != 0:
        dir = "output/"
        nome_arquivo = dir + arquivo + ".txt"
        # Converter a matriz em uma representação em string - CONTEUDO DO ARQUIVO - PESOS SEPARADOS POR TAB
        matriz_em_texto = "\n".join(["\t".join(map(str, linha)) for linha in matriz])
        with open(nome_arquivo, "w") as arquivo:
            arquivo.write(matriz_em_texto)
        print("Arquivo de instância gerado:", nome_arquivo)
    return matriz

## ==================================================================================================================================
# retorna qv, V, qa, A
def matriz_para_listas(grafo):
    qv = len(grafo)
    qa = 0
    A = [] # Conjunto de arestas e pesos
    V = [] # Conjunto de vértices
    for i in range(0, qv):
        V.append(i)
        for j in range(i+1, qv):
            w = int(grafo[i][j])
            if (w != 0): #Se o peso for zero não tem aresta.
                qa+=1
                A.append((i,j,w))
            #   print("Aresta:(", i ,"--", j ,") Peso:", w)
            #print(i, " - ",j)
    print("\nQuantidade de Vértices: qv =",qv)
    print("Conjunto de Vértices: V =",V)
    print("\nQuantidade de Arestas: qa =",qa)
    print("Conjunto de Arestas: A =",A)

    return qv, V, qa, A
 
## ==================================================================================================================================

# Função para ler as instâncias de arquivos de matrizes... # os dados no arquivo com dados deve estar separados por "," vírgula. Retorna uma matrz de pesos.
def ler_arquivo_instancia(arquivo):
  matriz = []
  with open(arquivo, "r") as arquivo:
    for linha in arquivo:
      # remove o caractere de quebra de linha do final da linha
      linha = linha.rstrip(", \n")
      linha = (linha.split(", "))
      i=0
      for elemento in linha:
        linha[i] = int(elemento)   # Modifique int para float para mudar o tipo de dado
        i+=1
      matriz.append(linha)
  return matriz

## ==================================================================================================================================

# recebe lista de vértices "[(u, v, w)]" e constroe matriz de adjacência
def construir_grafo(vertices):
    grafo = defaultdict(list)
    for v in vertices:
        u, v, peso = v
        grafo[u].append((v, peso))
        grafo[v].append((u, peso))
    return grafo



### SUBSTITUINDO A FUNÇÃO DE DIÂMETRO PELA FUNÇÃO DO NETWORK-X 
## ==================================================================================================================================
# entrada no formado de lista (u, v, w)
def calcular_diametro(arestas_uvw):    
    arestas_uv = []
    custo_total = 0
    for a in arestas_uvw:
        arestas_uv.append((a[0], a[1]))
        custo_total+=a[2]

    # Criar um grafo direcionado (ou não direcionado) a partir da lista de arestas com pesos
    grafo = nx.Graph(arestas_uv)
    # Calcular o diâmetro
    diametro = nx.diameter(grafo)
        
    # print(f"O diâmetro do grafo é: {diametro}")
    # print(f"O custo total da árvore é: {custo_total}")
    return custo_total, diametro

## ==================================================================================================================================
## DIJKSTRA <<<---
# Usado dentro  da funçaõ calcular diâmetro para medir o diâmetro.
# entrada do grafo: Lista de arestas (u, v, w)
def dijkstra(grafo, origem):
    distancia = defaultdict(lambda: sys.maxsize)
    distancia[origem] = 0
    num_arestas = defaultdict(int)
    num_arestas[origem] = 0
    fila = [(0, origem)]
    while fila:
        dist_u, u = heappop(fila)
        for v, peso in grafo[u]:
            dist_v = dist_u + peso
            if dist_v < distancia[v]:
                distancia[v] = dist_v
                num_arestas[v] = num_arestas[u] + 1                
                heappush(fila, (dist_v, v))
    return distancia, num_arestas



## ==================================================================================================================================
# entrada no formado de lista (u, v, w)
def calcular_diametro_velho(vertices):
    grafo = construir_grafo(vertices)
    diametro = 0
    num_arestas_diametro = 0
    for u in grafo:
        distancia, num_arestas = dijkstra(grafo, u)
        max_dist = max(distancia.values())
        if max_dist > diametro:
            diametro = max_dist
            num_arestas_diametro = max(num_arestas.values())

    return diametro, num_arestas_diametro

## ==================================================================================================================================

def list_uvw_to_uv(vetor_uvw):
    soma = 0
    vetor_uv = []
    for x in vetor_uvw:        
        soma+=x[2]
        vetor_uv.append((x[0], x[1]))
    return vetor_uv, soma
## ==================================================================================================================================

#Convertendo a AGM para uma lista UVW.
def list_uv_to_uvw(list_uv, MATRIX):
    lista_uvw = []
    for a in list_uv:
        peso = MATRIX[a[0]][a[1]]
        lista_uvw.append((a[0], a[1], peso))
    return lista_uvw

## ==================================================================================================================================
#Convertendo uma lista UVW para imposrtação no site GraphOnline e visualizar o grafo de forma rápida.
def list_uvw_to_graphOnLine(lista_uvw):
    G_online = []
    for a in lista_uvw:
        aresta = f"{a[0]}-({a[2]})-{a[1]}"
        G_online.append(aresta)
        print(aresta)
    return G_online   

## ==================================================================================================================================

def calcular_custo(vetor_uvw):
    soma = 0    
    for x in vetor_uvw:        
        soma+=x[2]        
    return soma

## ==================================================================================================================================
# o parâmatro grafo é uma matrix de pesos
def OTT(grafo, D_limite, display=0, show=0):
    tempo_inicial = time.time()
    # grafo = ler_arquivo_instancia(instancia)
    # Gerando conjunto de vértices a partir da matriz de pesos...
    V = []
    nV = len(grafo)
    for v in range(nV):
        V.append(v)

    infinito = 999999999
    Q = []
    Tv = []
    Ta = []
    S = []
#   D_limite = 4
    D = 0
    CTotal = 0
    Q = V.copy()
    # Vértice incial  (Pode ser aleatório ou determinado)
    i = random.choice(Q) # Nó inicial selecionado aleatóriamente
    Q.remove(i)
    Tv.append(i)
    while len(Q) > 0:
        if display: print("Visitados:", Tv, "A visitar Q =",Q)
        AVMP_select = [] # Conj. de arestas em Tv que se conectam a Q.
        Cmin = infinito
        for j in Q:
            for i in Tv:
                Cij = grafo[i][j]
                if Cij > 0 and i not in Q:
                    # print(f"({i}--{j}): {Cij}")
                    AVMP_select.append([i, j, Cij])
                v = j
        AVMP_select = sorted(AVMP_select, key=itemgetter(2)) # Ordenando vetor pelo peso (indice 2)
        if display: print("Ordem de menor peso:", AVMP_select)

        # Decidir qual aresta entra na solução...
        erro = 0
        encontrou = False
        while len(AVMP_select) > 0:
            A_temp = AVMP_select.pop(0)
            Ta.append(A_temp)
            CD, D = calcular_diametro(Ta)
            if D <= D_limite:
                if display: print("OK! -----> D =",D,"< D-limite =",D_limite)
                u = A_temp[0]
                v = A_temp[1]
                Cmin = A_temp[2]
                CTotal+=Cmin
                if display: print(Ta, "<<<--- Entrou na solução :)")
                encontrou = True
                break
            else:
                if display: print("Diâmetro excedido",D,"<",D_limite, "Tentar outra aresta")
                Ta.pop()
        if not encontrou:
            erro+=1

        Tv.append(v)
        Q.remove(v)

        # if display: print("-"*75,"\n")


    # print("="*100)
    if display: print("Finalizado:")

    tempo_final = time.time()
    tempo_execucao = tempo_final - tempo_inicial
    if display:
        print("Tempo de execução:", round(tempo_execucao,3),"segs.")
        print("Custo da árvore:", CTotal)
        print("Diâmetro:", D)
    if erro > 0:
        print("Não foi possível encontrar solução com esse Diâmetro :(")
    if display: print("Vértices:", nV)
    
    if display: print("Solução:", len(Ta),"Arestas: -->",  Ta)

    if not(len(Ta) == nV-1):
        print('SOLUÇÃO INVÁLIDA')
        valido = False
    else:
        if display: print('SOLUÇÃO OK')
        valido = True

    # Árvore de solução
    AS = []
    for A in Ta:
        AS.append((A[0],A[1]))
    if show:
        mostrar_grafo(grafo, AS)    
    return CTotal, D, valido, AS
## ==================================================================================================================================

# Classe usanda dentro da função: verifica_grafo
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x != root_y:
            self.parent[root_x] = root_y


## ==================================================================================================================================
# Verifica se dado um conjunto de arestas u,v forma ciclo e se é uma árvore.

def verifica_grafo(edges, num_vertices, display=0):
    if len(edges) != (num_vertices - 1):
        if display: print("Não é uma árvore :( ", end="") #- Não é uma árvore (número de arestas incorreto)
        return False, False  # Não é uma árvore (número de arestas incorreto)
    union_find = UnionFind(num_vertices)
    for edge in edges:
        u, v = edge
        if union_find.find(u) == union_find.find(v):
            if display: print("Contém Ciclo :( ", end="") # - Tem ciclo e também não é uma árvore
            return True, False  # Tem ciclo, mas não é uma árvore
        union_find.union(u, v)
    #print("OK! VÁLIDO! :) ", end="") # - Não tem ciclo e é uma árvore
    return False, True  # Não tem ciclo e é uma árvore

## ==================================================================================================================================
# Função Kruskal para encontrar a Árvore Geradora Mínima (AGM)
def kruskal(weight_matrix):
    n = len(weight_matrix)
    edges = []  # Lista de arestas
    total_cost = 0  # Custo total da AGM

    # Constrói a lista de arestas
    for i in range(n):
        for j in range(i + 1, n):
            if weight_matrix[i][j] > 0:  # Se a aresta existe (peso > 0)
                edges.append((i, j, weight_matrix[i][j]))  # Adiciona a aresta à lista
    
    edges.sort(key=lambda x: x[2])  # Ordena as arestas por peso

    uf = UnionFind(n)  # Cria uma instância da classe UnionFind
    mst = []  # Lista de arestas da AGM

    # Itera sobre as arestas em ordem crescente de peso
    for edge in edges:
        u, v, weight = edge
        if uf.find(u) != uf.find(v):  # Verifica se a aresta forma um ciclo
            uf.union(u, v)  # Une os conjuntos representados pelos pais de u e v
            mst.append(edge)  # Adiciona a aresta à AGM
            total_cost += weight  # Incrementa o custo total da AGM
    
    return mst, total_cost  # Retorna a lista de arestas da AGM e o custo total

## ==================================================================================================================================
def plotar_grafico_linhas(conjuntos, arquivo=0):  
    # Defina o tamanho da figura (largura x altura) em polegadas
    plt.figure(figsize=(10, 4))
    i = 0
    for c in conjuntos:
        # Crie uma lista de números de geração correspondentes (1, 2, 3, ...)
        geracoes = list(range(0, len(c)))
        # Crie o gráfico de linha para a primeira série de dados
        plt.plot(geracoes, c, marker='.', linestyle='', label=f'Geração{i}')
        i+=1
   
    # Rotule os eixos
    plt.xlabel('Indivíduo')

    plt.ylabel('Custo/Aptidão')

    # Adicione um título
    plt.title(f'Evolução de Dados')    

    # Adicione uma legenda
    # plt.legend(loc='lower right')
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
    plt.grid(True)    

    # Salve a figura em alta resolução
    if arquivo != 0:
        dir = "output/"
        plt.savefig(f"{dir}Pop_{arquivo}.png", format="png", dpi=200)
    
    # Exiba o gráfico
    plt.show()

## ==================================================================================================================================

def plotar_grafico_linhas_simples(lista, texto="", arquivo=0):
    geracoes = list(range(0, len(lista)))
    # Crie o gráfico de linha para a primeira série de dados
    plt.plot(geracoes, lista, marker='.', linestyle='-', label=f'Gerações')
   
    # Rotule os eixos
    plt.xlabel('Geração')

    plt.ylabel('Custo/Aptidão')

    # Adicione um título
    plt.title(f'Evolução de Dados')    

    # Adicione uma legenda
    # plt.legend(loc='lower right')
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1))


    # Adicione texto na figura usando coordenadas de figura        
    coordenadas_figura = (0.5, 0)  # Coordenadas de figura (x, y)
    plt.figtext(*coordenadas_figura, texto, ha='center', va='center', fontsize=10, color='#2b6e9d')  ##1f77b4
    plt.grid(True)

    # Salve a figura em alta resolução
    if arquivo != 0:
        dir = "output/"
        plt.savefig(f"{dir}Melhores_{arquivo}.png", format="png", dpi=200)

    # Exiba o gráfico
    plt.show()
   
## ==================================================================================================================================
def info_matriz(MATRIZ, display=0):
    nV = len(MATRIZ)
    print(f"Grafo completo K{nV}","\n","-"*100,"\nMatriz de Pesos:")
    for linha in MATRIZ:
        print(linha)
    print("-"*100,"\nINFORMAÇÕES SOBRE ESTA INSTÂNCIA\n","-"*100)
    print("Número de vértices: ", nV)
    print("Número de arestas de Árvores Geradoras:", nV-1)
    print(f"Quantidade de arestas do Grafo K{nV}:", "n*(n-1))/2)",int((nV*(nV-1))/2))
    print("Número de Árvores Geradoras Possíveis:", "n^(n-2)",nV**(nV-2))

    AGM, custo_AGM = kruskal(MATRIZ)
    CDm, Dm = calcular_diametro(AGM)
    AGM, custo = list_uvw_to_uv(AGM)
    if display:
        # f.mostrar_grafo(MATRIZ, filename=f"Grafo_K{nV}", salvar=0, show=0)
        mostrar_grafo(MATRIZ, AGM, Dm, CDm, custo, filename=f"Grafo_K{nV}com AGM", salvar=0, show=0)

    #Conjunto de Vértices do grafo.
    cV = []
    for v in range(0, len(MATRIZ)):
        cV.append(v)

    custo_AGM
    print("Diâmetro da AGM:", Dm)
    print("Custo ótimo da AGM:", custo_AGM, AGM)

## ==================================================================================================================================
# Função para mostrar gráfico comparativo de custos entre backbone e AG para n indivíduos.
def mostrar_graficos_linhas_sobrepostas(vetor_custos_backbone, vetor_custos_arvore, display=0):
    import matplotlib.pyplot as plt

    eixo_x = []
    for k, i in enumerate(vetor_custos_backbone):
        eixo_x.append( (f"i{k}"))

    # Dados para as séries 1 e 2
    x = eixo_x  # Números inteiros de 1 a 5
    y1 = vetor_custos_backbone
    y2 = vetor_custos_arvore

    # Criar o gráfico de linhas
    plt.plot(x, y1, label='C. Backbone', marker='.')  # Série 1
    plt.plot(x, y2, label='C. da AG-RD', marker='.')  # Série 2

    # Adicionar rótulos aos eixos
    plt.xlabel('Indivíduos')
    plt.ylabel('Custo')

    # Adicionar título ao gráfico
    plt.title('Custo do Backbone X Custo da AG')

    # Adicionar legenda
    plt.legend()

    # Adicionar valores sobre as linhas
    if display:
        for i, txt in enumerate(y1):
            plt.annotate(txt, (x[i], y1[i]), textcoords="offset points", xytext=(0,10), ha='center', color='black')

        for i, txt in enumerate(y2):
            plt.annotate(txt, (x[i], y2[i]), textcoords="offset points", xytext=(0,-15), ha='center', color='black')

    # Adicionar grade
    plt.grid(True, linestyle='--', alpha=0.7)

    # Exibir o gráfico
    plt.show()
## ==================================================================================================================================
    
# completando grafo com nós que não estão no backbone...
def completar_chaves(backbone, MATRIX):
    cV = []
    for node in range(len(MATRIX)):
        cV.append(node)    
    tail = []
    for v in cV:
        if v not in backbone:
            tail.append(v)
    print(f"{backbone} + {tail}")    
    I = backbone + tail
    return I

## ==================================================================================================================================
###  SALVAR DADOS DE UMA VARIÁVEL EM UM ARQUIVO DE TEXTO

# Nome do arquivo de texto
def salvar_dados_em_texto(variavel, arquivo):    
    # Abrir o arquivo em modo de escrita
    with open(arquivo, "w") as arquivo:
        # Escrever os dados no arquivo
        arquivo.write(str(variavel) + "\n\n")
    print("Dados salvos com sucesso em", arquivo)

def mostrar_data_hora():
    # Obter o timestamp atual
    timestamp = datetime.now()

    # Formatando o timestamp conforme o formato desejado
    formato = "%d/%b/%Y às %Hh:%Mm:%Ss"
    timestamp_formatado = timestamp.strftime(formato)

    # Imprimir o timestamp formatado
    print("Tempo atual:", timestamp_formatado)


## ==================================================================================================================================
###  EXPORTAR GRAFO EM LISTA WVW PARA XML DO GRAPH-ONLINE

def exportar_xml_GraphOnline(niveis, lista_uvw, arquivo, mostrar_pesos=1, mostrar_arestas=1, largura=1900, altura=1000, espacamento=30):
    # Área de plotagem do grafo
    largura = 1900
    altura = 1000
    espacamento = 30
    # Calculando altura entre os níveis (Altura dos degraus)
    dist_niveis = int(altura/len(niveis))
    # print(dist_niveis)
    # gerando vetor de coordenadas e conjunto de vértives na mesma ordem da solução
    cv = []
    coordenadas = []
    for k, nivel in enumerate(niveis):
        distX = largura/(len(nivel)+1)
        for x, no in enumerate(nivel):
            coordenadas.append(((x+1)*distX, k*dist_niveis + espacamento))
            cv.append(no)

    # print(len(coordenadas), coordenadas)
    # print(len(cv), cv)
    nodes = ""
    # gerando vetor de nós
    for k, i in enumerate(cv):
        node = f'<node positionX="{coordenadas[k][0]}" positionY="{coordenadas[k][1]}" id="{i}" mainText="{i}" upText="" size="35" ></node>'
        nodes+=(node)
    # gerando arestas...
    edges = ""
    if mostrar_arestas:
        # Percorre a árvore e monta a lista em formato XML a lista de arestas
        for k, A in enumerate(lista_uvw):
            if mostrar_pesos:
                peso = A[2]
                mostrarJS = 'true'
            else:
                peso = ""
                mostrarJS = 'false'
            edge = f'<edge source="{A[0]}" target="{A[1]}" isDirect="false" weight="{peso}" useWeight="{mostrarJS}" id="{k+1000}" text="" upText="" arrayStyleStart="" arrayStyleFinish="" model_width="1" model_type="0" model_curveValue="0.1" model_default="true" ></edge>'
            edges+=(edge)
    
    # Referência
    # converter lista para formato xml do GraphOnline
    # Exemplo de nó...
    # node = '<node positionX="140" positionY="82" id="0" mainText="6" upText="" size="35" ></node>'
    # edge = '<edge source="15" target="49" isDirect="false" weight="0.0555236" useWeight="true" id="10048" text="" upText="" arrayStyleStart="" arrayStyleFinish="" model_width="1" model_type="0" model_curveValue="0.1" model_default="true" ></edge>'


    # Montando documento XML final com nós e arestas do grafo
    header = '<?xml version="1.0" encoding="UTF-8"?><graphml><graph id="Graph" uidGraph="50" uidEdge="10049">'
    body = nodes + edges
    footer = '</graph></graphml>'

    document = header + body + footer

    # Salvar em arquivo com extensão: .graphml e importar no graph online.
    salvar_dados_em_texto(document, f"{arquivo}.graphml")


## ==================================================================================================================================


# # REORGANIZANDO A LISTA DE  NÍVEIS... PORÉM MANTENDO A MESMA HIERARQUIA... 
# ## APENAS PARA MELHORAR A APRESENTAÇÃO VISUAL DO GRAFO
# def organzizar_listas(niveis, lista_uvw):
#     niveis_organizados = []
#     sol_organizada = []

#     # for k, nivel in enumerate(niveis):

#     niveis_organizados.append(niveis[0])    
#     sol_organizada.append(lista_uvw[0])    
#     for k in range(len(niveis)-1):
#         print("Nivel:", k, "Nos", niveis[k])
#         nome_variavel = f"Niv{k+1}"
#         globals()[nome_variavel] = []
#         for n in niveis[k]:       
        
#             # percorrer o conjunto solução e ver quem se conecta no nível 0 e está na lista do nível k+1
#             print(f"Nós que se conectam com {n} em Niv.{k+1}",end="---> ")
#             for i, j, w in lista_uvw:
#                 if n == i and j in niveis[k+1] or n == j and i in niveis[k+1]:
#                     print(j, end=" ")
#                     globals()[nome_variavel].append(j)
#                     sol_organizada.append((i, j, w))
#             print()
#         print()
#         niveis_organizados.append(globals()[nome_variavel])
#     return niveis_organizados, sol_organizada

## ==================================================================================================================================

def grau_do_vertice(vertice, lista_arestas):
    grau = 0
    for aresta in lista_arestas:
        u, v, _ = aresta  # Desempacotar a aresta
        if u == vertice or v == vertice:
            grau += 1
    return grau

# Exemplo de uso
# lista_arestas = [(1, 2, 0.5), (2, 3, 0.8), (1, 3, 0.6), (3, 4, 0.7)]
# vertice = 3
# grau = grau_do_vertice(vertice, lista_arestas)
# print("Grau do vértice", vertice, ":", grau)

## ==================================================================================================================================

# obtendo a partir da lista de arestas da árvore de solução os nos com grau 1
# ENCONTRAR NÓS FOLHA!
def encontrar_nos_grau_um(lista_arestas):
    graus = {}  # Dicionário para manter o grau de cada nó
    for aresta in lista_arestas:
        u, v, _ = aresta  # Desempacotar a aresta
        # Incrementar o grau de u e v
        graus[u] = graus.get(u, 0) + 1
        graus[v] = graus.get(v, 0) + 1
    
    nos_grau_um = [no for no, grau in graus.items() if grau == 1]
    return nos_grau_um
## ==================================================================================================================================

def is_valid_tree(edges):
    """
    Verifica se um grafo representado pelas arestas é uma árvore válida.
    Args:
        edges: Lista de arestas no formato (u, v, w).
    Returns:
        True se o grafo é uma árvore válida, False caso contrário.
    """
    # Criar um grafo vazio
    G = nx.Graph()

    # Adicionar arestas ao grafo
    G.add_weighted_edges_from(edges)

    # Verificar se o grafo é acíclico
    if not nx.is_forest(G):
        return False

    # Verificar se o grafo é conexo
    if not nx.is_connected(G):
        return False

    # Se passar pelas duas condições, o grafo é uma árvore válida
    return True

## ==================================================================================================================================

# Verifica qual a melhor conexão de um nó i com um j e seu custo.
def melhor_conexao(MATRIZ, i, display=0):    
    inf = 99999999
    min = inf
    menor_conexao = i
    for j, w in enumerate(MATRIZ[i]):
        if not w == 0:
            if w < min:
                min = w
                v = j
            # print(j, w)
    if display:        
        print(f"Melhor conexão de {i} é com {v}: {min}")
    return i, v, min

## ==================================================================================================================================

def melhores_conexcoes_no(MATRIZ, i, corte=1, display=0):
    corte = int(len(MATRIZ)*corte)
    lista = []
    pesosIJ = MATRIZ[i].copy()
    for j, w in enumerate(pesosIJ):
        # print(i, j, w)
        if not i == j:
            lista.append((i, j, w))
    lista = sorted(lista, key=lambda x: x[2])
    if display: print(lista[:corte])
    return lista[:corte]

## ==================================================================================================================================

# CONVERTER ÁVORE (U, V, W) PARA DICIONÁRIO DE AJACÊNCIA...
def lista_para_dic_adjacencia(lista_arestas_uvw):
    adjacencia = {}

    for u, v, w in lista_arestas_uvw:
        if u not in adjacencia:
            adjacencia[u] = []
        if v not in adjacencia:
            adjacencia[v] = []
        adjacencia[u].append((v, w))  # Adiciona v como adjacente a u com peso w
        adjacencia[v].append((u, w))  # Adiciona u como adjacente a v com peso w (se for uma árvore, isso pode não ser necessário)

    return adjacencia

## ==================================================================================================================================

# informe um nó e vai retornar o índice da lista a a tupla com a Aresta e peso
def procura_no(no, lista_uvw):
    for pos, A in enumerate(lista_uvw):
        if A[0] == no or A[1] == no:
            return pos, A

## ==================================================================================================================================

def trocar_aresta(posicao_aresta_a_sair, nova_aresta, lista_uvw):
    lista_uvw.pop(posicao_aresta_a_sair)
    lista_uvw.append(nova_aresta)
    # return lista_uvw

def desfaz_troca(aresta_anterior, lista_uvw):
    lista_uvw.pop()
    lista_uvw.append(aresta_anterior)
    # return lista_uvw

# def trocar_aresta(posicao, nova_aresta, lista_uvw):
#     lista_uvw[posicao] = nova_aresta
#     # lista_uvw.append(nova_aresta)
#     # return lista_uvw

# def desfaz_troca(aresta_anterior, lista_uvw):
#     lista_uvw.pop()
#     lista_uvw.append(aresta_anterior)
#     # return lista_uvw

## ==================================================================================================================================

def nivel_do_vertice(no, niveis):
    N = False
    for k, nivel in enumerate(niveis):
        if int(no) in nivel:
            N = k        
    return N

## ==================================================================================================================================

def troca_nivel(elemento, nivel_old,  nova_aresta, lista_niveis):
    if nova_aresta[0] == elemento:
        no = nova_aresta[1]
    else:
        no = nova_aresta[0]
    nivel_new = nivel_do_vertice(no, lista_niveis) + 1
    lista_niveis[nivel_old].remove(elemento)
    lista_niveis[nivel_new].append(elemento)
    
## ==================================================================================================================================

# CONVERTER LISTA DE NÍVEIS PARA DICIONÁRIO DE AJACÊNCIA...
def lista_para_dic_adjacencia(lista_arestas_uvw):
    adjacencia = {}

    for u, v, w in lista_arestas_uvw:
        if u not in adjacencia:
            adjacencia[u] = []
        if v not in adjacencia:
            adjacencia[v] = []
        adjacencia[u].append((v, w))  # Adiciona v como adjacente a u com peso w
        adjacencia[v].append((u, w))  # Adiciona u como adjacente a v com peso w (se for uma árvore, isso pode não ser necessário)

    return adjacencia

## ==================================================================================================================================

def lista_adjacencia(nos, arestas):
    # Inicializa a lista de adjacência como uma lista de listas vazias
    adjacencia = [[] for _ in range(len(nos))]

    # Preenche a lista de adjacência com base nas arestas
    for u, v, w in arestas:
        adjacencia[u - 1].append((v, w))  # Adiciona v como adjacente a u com peso w
        adjacencia[v - 1].append((u, w))  # Adiciona u como adjacente a v com peso w

    return adjacencia

## ==================================================================================================================================

# verificar se a árvore de saída realmente contempla todos os nós do grfo
def verificar_sol_cv(lista_uvw):
    cv = []
    for i in range(len(lista_uvw)+1):
        cv.append(i)        
    print(cv)
    for A in lista_uvw:
        if A[0] in cv:
            cv.remove(A[0])
        if A[1] in cv:
            cv.remove(A[1])
    print(cv)

## ==================================================================================================================================

def busca_conexoes_e_grau(no, lista_uvw, display=0):
    sub_lista = []
    grau = 0
    if display: print(f"Lista de nós conectados a {no}")
    sub_lista.append(no)
    for A in lista_uvw:
        if A[0] == no or A[1] == no:
            if display: print(A)    
            grau+=1
            sub_lista.append((A))
    return sub_lista, grau


## ==================================================================================================================================

# Esta função só será eficiente se os nós estiverem organizaos em níveis.
def procura_Pai(i, lista, lista_uvw, display=0):
    pai = [-1, -1]
    for A in lista_uvw:
        if (i == A[0] and A[1] in lista) or (i == A[1] and A[0] in lista):
            pai = A
            if display: print(A)
        
    # if display: print(f"Não controu um pai para {i}", pai)
    if i == pai[0]:
        pai = pai[1]
    else:
        pai =  pai[0]
    if display: print(f"Pai de {i} é {pai}")
    return pai

## ==================================================================================================================================

def organiza_listas(niveis, lista_uvw, display=0):
    # Inicializando a função com N0
    N = []
    A = []
    N.append((niveis[0]))
    if len(niveis[0]) > 1:
        A.append(lista_uvw[0])
    nord = niveis[0].copy()

    # Reorganizar Nível N+1 com base no Nível N
    # É preciso organizar a lista de Niveis e também a lista de Aretas.
    # nord = []
    k = 0
    while k < len(niveis)-1:        
        niveis_arrumados = nord.copy()
        nord = []
        if display: print(f"Lista de organizada do nível {k}: ({len(niveis_arrumados)}) {niveis_arrumados}")
        niveis_verificacao = niveis[k+1].copy()
        if display: print(f"Lista de Verificaçção do nível {k+1}: ({len(niveis_arrumados)}) {niveis_verificacao}")
        for n in niveis_arrumados:
            if display: print(f"{n}-->", end=" ")
            for i, j, w in lista_uvw:
                if n == i and j in niveis_verificacao:
                    if display: print(j, end=" ")
                    nord.append(j)
                    A.append((i, j, w))
                elif n == j and i in niveis_verificacao:
                    if display: print(i, end=" ")
                    nord.append(i)
                    A.append((i, j, w))   
            if display: print()
        N.append(nord)
        k+=1
    # Entregando a árvore organizada e nova lista de níveis
    if display: print("-"*120)
    soma = 0
    for niv in N:
        soma+=len(niv)    
    if display: 
        print(soma, N)        
        print(len(A), A)
    return N, A

## ==================================================================================================================================
# ANALISANDO UMA LISTA DE ARESTAS - UVW e VERIFICANDO AS CONEXÕES ÓTIMAS
def verifica_e_gera_lista_de_arestas_otimas(MATRIZ, lista_uvw, display=0):
    nos_otimos = []
    are_otimas = []
    arestas_nao_otimas = []
    nos_nao_otimos = []
    ### ANALISADOR DE ARESTAS ÓTIMAS.
    for k, A in enumerate(lista_uvw):
        if display: print(f"Analisando: ({A[0]}--{A[1]}: {A[2]})")
        aresta_verificada = (melhor_conexao(MATRIZ, A[0]))
        if A[1] == aresta_verificada[1]:
            if display: print("ótima")
            are_otimas.append((A[0], A[1]))
            nos_otimos.append(A[0])
            nos_otimos.append(A[1])
        else:
            arestas_nao_otimas.append((A[0], A[1]))
            nos_nao_otimos.append(A[0])

    print(f"De {len(lista_uvw)}, {len(are_otimas)} ótimas e {len(arestas_nao_otimas)} = {(len(are_otimas)/len(lista_uvw)*100):.3f}%") 
    return are_otimas, nos_otimos, arestas_nao_otimas, nos_nao_otimos