def diametro(arestas, vertice_origem, vertice_destino):
    # Inicializa um dicionário para mapear vértices às suas arestas correspondentes
    grafo = {}
    for aresta in arestas:
        v1, v2 = aresta
        if v1 not in grafo:
            grafo[v1] = []
        if v2 not in grafo:
            grafo[v2] = []
        grafo[v1].append(v2)
        grafo[v2].append(v1)

    # Inicializa uma lista de vértices visitados
    visitados = set()

    # Inicializa uma fila para o algoritmo de busca em largura
    fila = [(vertice_origem, 0)]  # Tupla (vértice, número de arestas percorridas)

    while fila:
        vertice, num_arestas = fila.pop(0)
        if vertice == vertice_destino:
            return num_arestas
        if vertice not in visitados:
            visitados.add(vertice)
            for vizinho in grafo[vertice]:
                if vizinho not in visitados:
                    fila.append((vizinho, num_arestas + 1))

    # Se não for possível alcançar o vértice destino
    return -1

#arestas = [(0, 1), (1, 2), (0, 3)]

#print(diametro(arestas, 2, 3))

