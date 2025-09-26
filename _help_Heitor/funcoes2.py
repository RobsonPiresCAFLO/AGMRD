import networkx as nx
import numpy as np

def calcular_custo(vetor_uvw):
    soma = 0    
    for x in vetor_uvw:        
        soma+=x[2]        
    return soma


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


def grau_do_vertice(vertice, lista_arestas):
    grau = 0
    for aresta in lista_arestas:
        u, v, _ = aresta  # Desempacotar a aresta
        if u == vertice or v == vertice:
            grau += 1
    return grau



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




def troca_nivel(elemento, nivel_old,  nova_aresta, lista_niveis):
    if nova_aresta[0] == elemento:
        no = nova_aresta[1]
    else:
        no = nova_aresta[0]
    nivel_new = nivel_do_vertice(no, lista_niveis) + 1
    lista_niveis[nivel_old].remove(elemento)
    lista_niveis[nivel_new].append(elemento)



# CONVERTE GRAFO EM FORMATO NX OBJECT EM MATRIZ DE PESOS...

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

def nivel_do_vertice(no, niveis):
    N = False
    for k, nivel in enumerate(niveis):
        if int(no) in nivel:
            N = k        
    return N


# informe um nó e vai retornar o índice da lista a a tupla com a Aresta e peso
def procura_no(no, lista_uvw):
    for pos, A in enumerate(lista_uvw):
        if A[0] == no or A[1] == no:
            return pos, A
