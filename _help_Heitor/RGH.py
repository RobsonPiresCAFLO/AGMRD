import random
import sys

def transformar_em_string(arestas):
    arestas_str = []
    for aresta in arestas:
        u, v = aresta
        arestas_str.append(f"{u}-{v}")
    return "\n".join(arestas_str)

def transformar_em_string_custos(arestas, vetor_custos):
    arestas_str = []
    for i, aresta in enumerate(arestas):
        u, v = aresta
        custo = vetor_custos[i]
        arestas_str.append(f"{u}-({custo})-{v}")
    return "\n".join(arestas_str)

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
                diametro = float(linha.split()[1])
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


# Exemplo de uso
arquivo = 'instancias/c_v100_d10_1.txt'
grafo, valor_diametro = ler_grafo(arquivo)

grafo_ordenado = {}
for x in range(len(grafo)):
        grafo_ordenado[x] = {k: v for k, v in sorted(grafo[x].items(), key=lambda item: item[1])}


def ler_quantidade_no(arquivo):
    with open(arquivo, 'r') as file:
        # Lê a segunda linha do arquivo
        segunda_linha = next(file)
        # Lê a segunda coluna
        for _ in range(1):  # Pula a primeira e lê a segunda coluna
            segunda_coluna = next(file).split()[1]
        # Converte o valor para inteiro
        valor = int(segunda_coluna)
    return valor

def criar_vetor_ate_x(X):
    return list(range(X))

# Exemplo de uso
valor_X = ler_quantidade_no(arquivo)


def RGH():

    # Nós que já entraram na solução
    S = []

    # Conjunto de arestas da solução
    arestas = []

    # nos é o vetor de nós a visitar
    nos = criar_vetor_ate_x(valor_X)

    # Vetor de custos
    custos = []

    # Criar o vetor p inicializado com INFINITO
    p = [float('inf')] * len(nos)
    
    # Se o diâmetro for PAR
    if (valor_diametro % 2) == 0:
        no_aleatorio = random.choice(nos)
        p[no_aleatorio] = 0
        S.append(no_aleatorio)
        nos.remove(no_aleatorio)
        
    else:
        # Escolhe uma aresta aleatória
        no_aleatorio_1 = random.choice(nos)
        S.append(no_aleatorio_1)
        nos.remove(no_aleatorio_1)

        no_aleatorio_2 = random.choice(nos)
        S.append(no_aleatorio_2)
        nos.remove(no_aleatorio_2)

        p[no_aleatorio_1] = 0
        p[no_aleatorio_2] = 0


        arestas.append((no_aleatorio_1, no_aleatorio_2))
        custos.append(grafo[no_aleatorio_1][no_aleatorio_2])
        
    while (len(nos) != 0):

        no_aleatorio = random.choice(nos)
        melhor = float('inf')

        for i in range(len(S)):
            
            
            if (grafo[S[i]][no_aleatorio] < melhor) and ((p[S[i]] + 1) <= (valor_diametro / 2)):
                u = S[i]
                melhor = grafo[u][no_aleatorio]
                

        S.append(no_aleatorio)
        nos.remove(no_aleatorio)
        arestas.append((u, no_aleatorio))
        custos.append(grafo[u][no_aleatorio])
        p[no_aleatorio] = p[u] + 1

    return arestas, p #sum(custos)
    
a, b = RGH()
