from collections import defaultdict

def calcular_diametro(grafo):
    # Construir um dicionário de adjacências
    adjacencias = defaultdict(list)
    for aresta in grafo:
        u, v = aresta
        adjacencias[u].append(v)
        adjacencias[v].append(u)

    # Função para calcular a distância máxima de um vértice a todos os outros vértices
    def bfs(start):
        visitados = set()
        distancia = [-1] * len(adjacencias)
        fila = [(start, 0)]
        while fila:
            vertice, d = fila.pop(0)
            visitados.add(vertice)
            distancia[vertice] = d
            for vizinho in adjacencias[vertice]:
                if vizinho not in visitados:
                    fila.append((vizinho, d + 1))
        return max(distancia)

    # Calcular a distância máxima de todos os vértices
    diametros = []
    for vertice in range(len(adjacencias)):
        diametros.append(bfs(vertice))

    # O diâmetro do grafo é o máximo das distâncias máximas calculadas
    return max(diametros)

# Grafo fornecido
#solucao_inicial = [(15, 17), (15, 45), (45, 13), (15, 19), (15, 23), (45, 39), (45, 30), (17, 34), (34, 26), (23, 40), (45, 36), (45, 35), (19, 7), (34, 33), (45, 44), (23, 14), (23, 11), (45, 47), (17, 49), (45, 10), (45, 8), (19, 38), (45, 3), (49, 9), (34, 41), (45, 43), (45, 25), (34, 42), (19, 29), (34, 18), (17, 20), (45, 16), (45, 46), (45, 5), (34, 0), (45, 28), (45, 37), (20, 2), (17, 1), (19, 48), (45, 24), (45, 4), (45, 27), (45, 32), (19, 31), (45, 12), (19, 22), (34, 6), (45, 21)]

# Calcular e imprimir o diâmetro do grafo
#print(calcular_diametro(solucao_inicial)