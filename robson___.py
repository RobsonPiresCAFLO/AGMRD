def opt_1(lista_uvw, lista_niveis):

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
                        if (grau_vertice(solucao_inicial, i) == 1):
                            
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
        

def adocao_sub_arvore(lista_uvw, lista_niveis):

    solucao_inicial = [(x[0], x[1]) for x in lista_uvw]

    max_node = max(max(sublist) for sublist in lista_niveis)  
    p = [-1] * (max_node + 1)  

    for depth, sublist in enumerate(lista_niveis):
        for node in sublist:
            p[node] = depth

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

                    arvore = adicionar_pesos_ao_grafo(solucao_inicial_atualizada, grafo)
                    profundidade = agrupar_nos_por_profundidade(p)

                    return arvore, profundidade
                    
                    
                else:
                    solucao_inicial = solucao_inicial_copia
                    p = p_copia
                    

            
            
    arvore = adicionar_pesos_ao_grafo(solucao_inicial, grafo)
    profundidade = agrupar_nos_por_profundidade(p)

    return arvore, profundidade