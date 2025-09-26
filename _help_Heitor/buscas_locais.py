import time
from funcoes2 import is_valid_tree, calcular_diametro, troca_nivel, grau_do_vertice, melhor_conexao
from funcoes2 import calcular_custo, procura_no, converte_lista_em_matriz
from mostrar_grafo import adicionar_pesos_ao_grafo, agrupar_nos_por_profundidade
import networkx as nx
from RGH import grafo
from main import a, b

# 8 Tipos de busca em vizinhança para grafos:

# EE - Edge Exchange        
# NS - Node Swap            
# SO - Subtree Optimize     
# HE - Hierarchy Exchange   
# HR - Hierarchy Rotation   
# LF - Leaf Reallocation    
# PS - Parent Swap          
# LC - Level Change         


# BUSCA LOCAL - PERCORRENDO NÍVEIS... Começando de baixo para cima sem incluir o nível 0
def busca_local_por_niveis(MATRIZ, solucao_inicial, niveis, valor_diametro, display=0):

    solini = solucao_inicial.copy()
    nova_lista_niveis = niveis.copy()
    tempo_inicial = time.time()
    custo_atual = calcular_custo(solini)
    print("Custo inicial:", custo_atual)
    mudancas_feitas = 0
    testes = 0
    for k, nivel in enumerate(reversed(niveis)):
        ordem_nivel = len(niveis) -k-1
        if display: print(f"Nivel {ordem_nivel}", "-"*70)
        for n in nivel:
            if not ordem_nivel == 0:
                testes+=1
                if display: print(f"T{testes} --> Nó: {n:2d}", end=" --> ")
                grau = grau_do_vertice(n, solini)            
                if display: print("Grau:", grau)
                
                if grau == 1:                
                    # prcocura na matriz quam a melhor conexão para o nó do nível "ordem_nivel". (A princípio Não dá pra saber qual o nível do nós de destino...)
                    nova_aresta = melhor_conexao(MATRIZ, n, display)
                    if display: print("New:", nova_aresta)
                    pos, aresta_velha = procura_no(n, solini)
                    if display: print("Old:", aresta_velha)
                    if nova_aresta[2] < aresta_velha[2]:
                        if display: print("Compensa trocar... Posição", pos)
                        solini[pos] = nova_aresta
                        
                        # # Verifica se é uma árvore
                        if is_valid_tree(solini):
                            #verifica o diametro
                            novo_custo, novo_D = calcular_diametro(solini)                        
                            if display: print("novo_custo:", novo_custo, "D =", novo_D)                        
                            if novo_custo < custo_atual and novo_D == valor_diametro:
                                custo_atual = novo_custo
                                print(f"OK Aceita troca: Niv:{ordem_nivel} pos:{pos:2} \tda {aresta_velha} \tpor {nova_aresta}")
                                troca_nivel(n, ordem_nivel, nova_aresta, nova_lista_niveis)
                                mudancas_feitas+=1
                            else:
                                solini[pos] = aresta_velha
                                if display: print("Desfeito por violar o diâmetro")
                        else:
                            solini[pos] = aresta_velha
                            if display: print("Desfeito por não ser uma árvore")
                    else:
                        if display: print("Já tem conexão ótima")
            if display: print("-"*30)

    print("Mudanças realizadas:", mudancas_feitas)
    if display: print(f"Nº de arestas: {len(solini)} - É uma árvore válida? {is_valid_tree(solini)}")
    custo, Diam = calcular_diametro(solini)
    print("Custo:", custo, "Diametro:", Diam)
    tempo_final = time.time()
    tempo_execucao = tempo_final - tempo_inicial
    tempo = round(tempo_execucao,3)
    if display: print("Tempo de execução:", tempo,"segs.")
    # return custo, Diam, solini, nova_lista_niveis, tempo_execucao
    return {'custo': custo, 'Di': Diam, 'lista_uvw': solini, 'niveis': nova_lista_niveis, 'tempo': tempo_execucao}


aaa = adicionar_pesos_ao_grafo(a, grafo)
bbb = agrupar_nos_por_profundidade(b)


arvore = nx.Graph()
for u, v, w in aaa:
    arvore.add_edge(u, v, weight=w)

matriz = converte_lista_em_matriz(arvore)

#busca_local_por_niveis(matriz, a, b, valor_diametro)
