from funcoes import grau_do_vertice 
import math
import copy

### FUNÇÕES AUXILIARES


def remover_arestas(solucao, vertice):
    return [tupla for tupla in solucao if vertice not in tupla]

def encontrar_pai(edges, node):
    # Cria um dicionário para mapear cada nó ao seu pai
    parent_map = {}
    
    for u, v in edges:
        parent_map[v] = u
    
    # Retorna o pai do nó especificado, se ele existir no mapa
    return parent_map.get(node, None)

def inverter_tupla(edge_list, x, y):
    # Cria uma nova lista para armazenar os resultados
    new_edge_list = []
    
    for u, v in edge_list:
        if u == x and v == y:
            # Inverte a tupla
            new_edge_list.append((v, u))
        else:
            # Mantém a tupla original
            new_edge_list.append((u, v))
    
    return new_edge_list


def trocar_valores(vetor, X, Y):
    nova_solucao = []
    for par in vetor:
        if X in par and Y in par:
            # Se ambos X e Y estão no par, troque X por Y e Y por X
            novo_par = tuple(Y if valor == X else X if valor == Y else valor for valor in par)
        elif X in par:
            # Se apenas X está presente no par, troque X por Y
            novo_par = tuple(Y if valor == X else valor for valor in par)
        elif Y in par:
            # Se apenas Y está presente no par, troque Y por X
            novo_par = tuple(X if valor == Y else valor for valor in par)
        else:
            # Se nenhum X nem Y estão presentes, mantenha o par inalterado
            novo_par = par
        nova_solucao.append(novo_par)
    return nova_solucao



def create_adjacency_list(edges):
    adjacency_list = {}
    for edge in edges:
        u, v = edge
        if u not in adjacency_list:
            adjacency_list[u] = []
        if v not in adjacency_list:
            adjacency_list[v] = []
        adjacency_list[u].append(v)
    return adjacency_list


def dfs(graph, node, visited, descendants):
    visited[node] = True
    descendants.append(node)
    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(graph, neighbor, visited, descendants)


def get_all_descendants(graph, start_node):
    visited = [False] * len(graph)
    descendants = []
    dfs(graph, start_node, visited, descendants)
    return descendants[1:]  # Excluir o próprio nó inicial



def custo_total(solucao_viavel, grafo):
    custo_total = 0
    for i in range(len(solucao_viavel)):
            custo_total += grafo[solucao_viavel[i][0]][solucao_viavel[i][1]]
    return custo_total


def adicionar_pesos_ao_grafo(solucao_inicial, grafo):
    arestas_com_distancias = []
    for origem, destino in solucao_inicial:
        distancia = grafo[origem][destino]
        arestas_com_distancias.append((origem, destino, distancia))
    return arestas_com_distancias

def agrupar_nos_por_profundidade(p):
    # Encontrar o número máximo de profundidade
    max_profundidade = max(p)
    
    # Inicializar lista de listas
    lista_de_listas = [[] for _ in range(max_profundidade + 1)]
    
    # Adicionar nós à lista de listas com base na profundidade
    for no, profundidade in enumerate(p):
        lista_de_listas[profundidade].append(no)
    
    # Remover listas vazias (se existirem)
    lista_de_listas = [lista for lista in lista_de_listas if lista]
    
    return lista_de_listas



### =================================================================================================
def opt_1(lista_uvw, lista_niveis, grafo, valor_diametro):
    solucao_inicial = [(x[0], x[1]) for x in lista_uvw]
    max_node = max(max(sublist) for sublist in lista_niveis)  
    p = [-1] * (max_node + 1)  
    for depth, sublist in enumerate(lista_niveis):
        for node in sublist:
            p[node] = depth
    ultimo_nivel = math.floor(valor_diametro/2)    
    for i in range(len(p)):
        # Se o nó estiver no último nível, ele é folha, então não tem filhos
        if (p[i] == ultimo_nivel):
            for par in solucao_inicial:
                if i in par:
                    index_of_3 = par.index(i)
                    adjacent_value = par[1 - index_of_3]
                    indice = solucao_inicial.index(par)
                    break
            for j in range(len(p)):
                if (p[j] < ultimo_nivel):
                    if (grafo[j][i] < grafo[adjacent_value][i]):
                        del solucao_inicial[indice]
                        solucao_inicial.append((j, i))
                        #print(f"Antes: {p[i]}")
                        p[i] = p[j] + 1
                        #print(f"Depois: {p[i]}\n")
                        #print(j, i)
                        break
        #'''
        else:
            # Se o nó não estiver no ultimo nível
            for par in solucao_inicial:
                if i in par:
                    index_of_3 = par.index(i)
                    adjacent_value = par[1 - index_of_3]
                    indice = solucao_inicial.index(par)
                    break            
            for j in range(len(p)):
                if (i != j):                
                    if (grafo[j][i] < grafo[adjacent_value][i]):
                        # O nó é folha em um nível acima do último
                        # if (grau_vertice(solucao_inicial, i) == 1):
                        if (grau_do_vertice(i, lista_uvw) == 1):
                            if (p[j] < ultimo_nivel):
                                del solucao_inicial[indice]
                                solucao_inicial.append((j, i))
                                p[i] = p[j] + 1
                                #print(j, i)
                                #print("Melhora\n")
                                arvore = adicionar_pesos_ao_grafo(solucao_inicial, grafo)
                                profundidade = agrupar_nos_por_profundidade(p)                                    
                                return arvore, profundidade                            
    arvore = adicionar_pesos_ao_grafo(solucao_inicial, grafo)
    profundidade = agrupar_nos_por_profundidade(p)

    return arvore, profundidade


### =================================================================================================      

def adocao_sub_arvore(lista_uvw, lista_niveis, grafo, valor_diametro):
    solucao_inicial = [(x[0], x[1]) for x in lista_uvw]

    max_node = max(max(sublist) for sublist in lista_niveis)  
    p = [-1] * (max_node + 1)  

    for depth, sublist in enumerate(lista_niveis):
        for node in sublist:
            p[node] = depth

    custo_atual = custo_total(solucao_inicial, grafo)
    ultimo_nivel = math.floor(valor_diametro/2)
    

    for i in range(len(p)):
        # if (grau_vertice(solucao_inicial, i) > 1) and (p[i] > 0):
        if (grau_do_vertice(i, lista_uvw) > 1) and (p[i] > 0):

            adjacency_list = create_adjacency_list(solucao_inicial)
            #try:
            descendants = get_all_descendants(adjacency_list, i)
            #except Exception as e:
                #sol = remover_arestas_reversas(solucao_inicial)
                #return sol, p

            for j in range(len(descendants)):
                solucao_inicial_copia = copy.deepcopy(solucao_inicial)
                p_copia = copy.deepcopy(p)

                solucao_inicial_atualizada = trocar_valores(solucao_inicial, i, descendants[j])
                solucao_inicial_atualizada = inverter_tupla(solucao_inicial_atualizada, i, descendants[j])

                #p[i] += 1
                #p[descendants[j]] -= 1
                #print(j, i)
                                
                #return solucao_inicial_atualizada, p
                if (custo_total(solucao_inicial_atualizada, grafo) < custo_atual):
                    
                    aux = p[i]
                    p[i] = p[descendants[j]]
                    p[descendants[j]] = aux

                    arvore = adicionar_pesos_ao_grafo(solucao_inicial_atualizada, grafo)
                    profundidade = agrupar_nos_por_profundidade(p)

                    return arvore, profundidade                    
                else:
                    solucao_inicial = solucao_inicial_copia
                    p = p_copia
            
    arvore = adicionar_pesos_ao_grafo(solucao_inicial, grafo)
    profundidade = agrupar_nos_por_profundidade(p)

    return arvore, profundidade