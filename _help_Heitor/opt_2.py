from ler_grafo import ler_grafo, transformar_em_string, custo_total, encontrar_indice_vertice_na_solucao, grau_vertice
from ler_grafo import trocar_valores, create_adjacency_list, inverter_tupla, profundidade_maxima, get_all_descendants
from ler_grafo import vertices_conectados_diretamente, remover_arestas_reversas
from RGH import RGH, arquivo
import math
import random
import copy
#from main import solucao_inicial, p

# Exemplo de uso
arquivooo = 'instancias/c_v70_d7_3.txt'
grafo, valor_diametro = ler_grafo(arquivooo)


def opt_1(solucao_inicial, p):


    ultimo_nivel = math.floor(valor_diametro/2)
    
    for i in range(len(p)):
        
        if (p[i] < ultimo_nivel):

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
                        if (grau_vertice(solucao_inicial, i) == 1):
                            pass
                            '''
                            if (p[j] < ultimo_nivel):
                                    del solucao_inicial[indice]
                                    solucao_inicial.append((j, i))
                                    p[i] = p[j] + 1
                                    #print(j, i)
                                    #print("Melhora\n")
                                    return solucao_inicial, p
                            '''
                        else:
                            if (profundidade_maxima(solucao_inicial, i) == 1):

                                if (p[j] < p[i]):
                                    # Mude a profundidade de todos os nós filhos diretos e indiretos do i
                                    del solucao_inicial[indice]
                                    solucao_inicial.append((j, i))
                                    p[i] = p[j] + 1
                                    print(j, i)
                                    print(grafo[j][i])
                                    print(grafo[adjacent_value][i])
                                    #adjacency_list = create_adjacency_list(solucao_inicial)
                                    #descendants = get_all_descendants(adjacency_list, i)
                                    #print(descendants)
                                    #for x in range(len(descendants)):
                                        #p[descendants[x]] = p[i] + 1
                                    #print("Melhora\n")
                                    return solucao_inicial, p

                                    
    #sol = remover_arestas_reversas(solucao_inicial)
    return solucao_inicial, p


a = [(11, 63), (11, 45), (63, 20), (45, 62), (11, 37), (20, 28), (28, 56), (45, 4), (4, 65), (45, 40), (4, 23), (40, 66), (30, 3), (4, 14), (62, 12), (28, 68), (4, 17), (20, 51), (45, 8), (37, 59), (45, 0), (40, 26), (30, 46), (51, 50), (4, 52), (40, 49), (4, 43), (30, 69), (4, 57), (8, 10), (30, 21), (30, 31), (40, 61), (11, 2), (30, 64), (2, 36), (11, 6), (45, 1), (40, 13), (59, 15), (30, 48), (4, 41), (6, 67), (51, 9), (22, 32), (0, 42), (4, 16), (40, 38), (4, 34), (40, 24), (4, 54), (4, 33), (30, 53), (51, 60), (20, 25), (4, 55), (4, 35), (51, 5), (2, 39), (51, 7), (51, 44), (39, 47), (0, 18), (63, 27), (2, 29), (0, 58), (28, 19), (27, 22), (6, 30)]
b = [2, 2, 1, 3, 2, 3, 1, 3, 2, 3, 3, 0, 3, 3, 3, 3, 3, 3, 3, 3, 1, 3, 2, 3, 3, 2, 3, 1, 2, 2, 2, 3, 3, 3, 3, 3, 2, 1, 3, 2, 2, 3, 3, 3, 3, 1, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3, 3, 3, 2, 3, 3, 2, 0, 3, 3, 3, 2, 3, 3]

a, b = opt_1(a, b)