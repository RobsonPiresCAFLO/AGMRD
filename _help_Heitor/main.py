from ler_grafo import ler_grafo, transformar_em_string, custo_total, grau_vertice
from ler_grafo import trocar_valores, create_adjacency_list, inverter_tupla, profundidade_maxima, get_all_descendants
from RGH import arquivo
import math
import random
import copy

from BRKGA_sub_functions import BRKGA
import a_CARREGAR_LOTE_SOLUCOES_INICIAIS_PARA_ILS as OUT




# Exemplo de uso
grafo, valor_diametro = ler_grafo(arquivo)

# solução inicial: lista aninhada.
def opt_1(solucao_inicial, p):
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
                        if (grau_vertice(solucao_inicial, i) == 1):                            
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
                                    #print(j, i)
                                    adjacency_list = create_adjacency_list(solucao_inicial)
                                    descendants = get_all_descendants(adjacency_list, i)
                                    for x in range(len(descendants)):
                                        p[descendants[x]] = p[i] + 1
                                    #print("Melhora\n")
                                    return solucao_inicial, p
                        
                        '''
                                    
        #'''
    #sol = remover_arestas_reversas(solucao_inicial)
    return solucao_inicial, p
        

def adocao_sub_arvore(solucao_inicial, p):

    custo_atual = custo_total(solucao_inicial, grafo)
    ultimo_nivel = math.floor(valor_diametro/2)    

    for i in range(len(p)):
        if (grau_vertice(solucao_inicial, i) > 1) and (p[i] > 0):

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
                    return solucao_inicial_atualizada, p
                    
                    
                else:
                    solucao_inicial = solucao_inicial_copia
                    p = p_copia                    

                        
    #sol = remover_arestas_reversas(solucao_inicial)
    return solucao_inicial, p

def busca_local(solucao_inicial, p):
    # a estrutura aninhada, b list de níveis
    a, b = adocao_sub_arvore(solucao_inicial, p)

    for i in range(10):     
        a, b = adocao_sub_arvore(a, b)
        a, b = opt_1(a, b)
    return a, b


import funcoes as f
import  BRKGA_sub_functions as brsubs
grafo_nx, lista_uvw_completo, nV, D = f.ler_grafo_de_arquivo_lista_uvw(arquivo)
MATRIZ = f.converte_lista_em_matriz(grafo_nx)

## ============================================================================================================================
def main():
    melhor_solucao = []
    melhor_p = []

    custo = float('inf')
    for i in range(1, 300):
        print('='*20, ">>> BRKGA + ILS: Tentativa:", i, f" {arquivo} <<<<" ,'='*20)


        # Usando decoder do BRKGA para gerar soluções iniciais
        # chaves = brsubs.gerar_individuo(MATRIZ)        
        # sol = dec.decoder(D, chaves, MATRIZ)
        # y = sol['AG']
        # z = sol['niveis']   

        sol, tempo = BRKGA(150, 150, 0.4, 0.3, 0.3, 0.68, 0.68, D, MATRIZ)
        y = sol['AG']
        z = sol['niveis']  
        custo = sol['custo'] 

        # y lista_uvw ->> z -> Lista de niveis
        a = [(x[0], x[1]) for x in y]

        max_node = max(max(sublist) for sublist in z)  # Encontrar o maior nó em todas as sub-listas
        b = [-1] * (max_node + 1)  # Inicializar a lista p com -1

        for depth, sublist in enumerate(z):
            for node in sublist:
                b[node] = depth

        # ILS
        a, b = busca_local(a, b)
        print("Custo entrada:", custo)
        if (custo_total(a, grafo) < custo):
            custo = custo_total(a, grafo)
            print("Custo após ILS:", custo)
            melhor_solucao = a
            melhor_p = b
        print()
    print("Finalizado!")
    return melhor_solucao, melhor_p

a, b = main()