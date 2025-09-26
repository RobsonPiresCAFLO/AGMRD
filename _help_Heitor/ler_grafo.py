
def ler_grafo(arquivo):
    grafo = {}
    comecar = False
    diametro = None
    with open(arquivo, 'r') as file:
        for linha in file:
            linha = linha.strip()  # Remove espaços em branco no início e no fim da linha
            if linha.startswith("LIST OF ARCS"):
                comecar = True
                continue  # Pula a linha "LIST OF ARCS"
            elif linha.startswith("END"):
                break  # Encerra a leitura do arquivo
            elif linha.startswith("NODES") or linha.startswith("ARCS"):
                continue  # Pula as linhas de metadados
            elif linha.startswith("DIAMETER"):
                diametro = int(linha.split()[1])
                continue  # Pula a linha com o diâmetro
            elif comecar:
                # Processa as linhas de arestas
                partes = linha.split()  # Divide a linha em partes
                if len(partes) == 3:
                    origem, destino, custo = int(partes[0]), int(partes[1]), float(partes[2])
                    if origem not in grafo:
                        grafo[origem] = {}
                    grafo[origem][destino] = custo
                    if destino not in grafo:
                        grafo[destino] = {}
                    grafo[destino][origem] = custo  # Adiciona a conexão de volta
    return grafo, diametro

def transformar_em_string(arestas):
    arestas_str = []
    for aresta in arestas:
        u, v = aresta
        arestas_str.append(f"{u}-{v}")
    return "\n".join(arestas_str)

def custo_total(solucao_viavel, grafo):
    custo_total = 0
    for i in range(len(solucao_viavel)):
            custo_total += grafo[solucao_viavel[i][0]][solucao_viavel[i][1]]
    return custo_total

def dfs(graph, start, target, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    if start == target:
        return True
    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            if dfs(graph, neighbor, target, visited):
                return True
    return False

def can_reach_node(edges, start_node, target_node):
    # Criar um dicionário para armazenar os vizinhos de cada nó
    graph = {}
    for edge in edges:
        node1, node2 = edge
        if node1 not in graph:
            graph[node1] = []
        if node2 not in graph:
            graph[node2] = []
        graph[node1].append(node2)
        graph[node2].append(node1)

    # Verificar se o nó de destino é alcançável a partir do nó inicial
    visited = set()
    stack = [start_node]
    while stack:
        current_node = stack.pop()
        visited.add(current_node)
        if current_node == target_node:
            return True
        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                stack.append(neighbor)
    return False


def grau_vertice(edges, vertex):
    grau = 0
    for edge in edges:
        u, v = edge
        if u == vertex or v == vertex:
            grau += 1
    return grau

def encontrar_indice_vertice_na_solucao(solucao, vertice):
    for indice, tupla in enumerate(solucao):
        if vertice in tupla:
            return indice
    return None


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


def get_direct_descendants(graph, start_node):
    visited = [False] * len(graph)
    descendants = []
    dfs(graph, start_node, visited, descendants)
    return descendants[1:]  # Exclui o próprio nó inicial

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

def vertices_conectados_diretamente(lista_arestas, vertice_X):
    # Inicializa uma lista para armazenar os vértices conectados diretamente a vertice_X
    vertices_conectados = []
    
    # Itera sobre as arestas para encontrar os vértices conectados diretamente a vertice_X
    for aresta in lista_arestas:
        if aresta[0] == vertice_X:
            vertices_conectados.append(aresta[1])
        elif aresta[1] == vertice_X:
            vertices_conectados.append(aresta[0])
    
    return vertices_conectados

def profundidade_maxima(arestas, raiz):
    # Dicionário para armazenar os níveis de profundidade de cada nó
    niveis = {}

    # Função auxiliar para calcular os níveis de profundidade
    def calcular_niveis(no, profundidade):
        # Atualiza o nível de profundidade do nó
        niveis[no] = profundidade

        # Verifica os filhos diretos do nó
        for pai, filho in arestas:
            if pai == no:
                # Chama recursivamente a função para os filhos diretos
                calcular_niveis(filho, profundidade + 1)

    # Calcula os níveis de profundidade a partir da raiz
    calcular_niveis(raiz, 0)

    # Retorna a profundidade máxima encontrada
    return max(niveis.values())

