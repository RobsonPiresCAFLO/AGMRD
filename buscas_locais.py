
# 8 Tipos de busca em vizinhança para grafos:

# EE - Edge Exchange        
# NS - Node Swap            
# SO - Subtree Optimize     
# HE - Hierarchy Exchange   
# HR - Hierarchy Rotation   
# LF - Leaf Reallocation    
# PS - Parent Swap          
# LC - Level Change         

import time as t
import funcoes2 as f

## ========================================================================================================
# BUSCA LOCAL - PERCORRENDO NÍVEIS... Começando de baixo para cima sem incluir o nível 0
def child_node_swap(MATRIZ, D, solucao_inicial, niveis, display=0):
    tempo_inicial = t.time()
    solini = solucao_inicial.copy()
    nova_lista_niveis = niveis.copy()    
    custo_atual = f.calcular_custo(solini)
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
                grau = f.grau_do_vertice(n, solini)            
                if display: print("Grau:", grau)
                
                if grau == 1:                
                    # prcocura na matriz quam a melhor conexão para o nó do nível "ordem_nivel". (A princípio Não dá pra saber qual o nível do nós de destino...)
                    nova_aresta = f.melhor_conexao(MATRIZ, n, display)
                    if display: print("New:", nova_aresta)
                    pos, aresta_velha = f.procura_no(n, solini)
                    if display: print("Old:", aresta_velha)
                    if nova_aresta[2] < aresta_velha[2]:
                        if display: print("Compensa trocar... Posição", pos)
                        solini[pos] = nova_aresta
                        
                        # # Verifica se é uma árvore
                        if f.is_valid_tree(solini):
                            #verifica o diametro
                            novo_custo, novo_D = f.calcular_diametro(solini)                        
                            if display: print("novo_custo:", novo_custo, "D =", novo_D)                        
                            if novo_custo < custo_atual and novo_D == D:
                                custo_atual = novo_custo
                                if display: print(f"OK Aceita troca: Niv:{ordem_nivel} pos:{pos:2} \tda {aresta_velha} \tpor {nova_aresta}")
                                f.troca_nivel(n, ordem_nivel, nova_aresta, nova_lista_niveis)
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

    custo, Diam = f.calcular_diametro(solini)
    tempo_final = t.time()
    tempo_execucao = tempo_final - tempo_inicial
    tempo = round(tempo_execucao,3)
    if display: 
        print("Mudanças realizadas:", mudancas_feitas)
        print(f"Nº de arestas: {len(solini)} - É uma árvore válida? {f.is_valid_tree(solini)}")
        print("Custo:", custo, "Diametro:", Diam)    
        print("Tempo de execução:", tempo,"segs.")    
    return {'custo': custo, 'Di': Diam, 'lista_uvw': solini, 'niveis': nova_lista_niveis, 'tempo': tempo_execucao}


## ========================================================================================================
# Procura na árvore os nós folha e verifica e está conectado ao seu melhor nó. Faz a tentativa de troca, se não melhorar ou violar o diâmetro dezfaz.
def busca_local_por_lista_uvw(MATRIZ, D, solini, display=0):
    tempo_inicial = t.time()
    mudancas_aceitas = 0
    novo_custo, novo_D = f.calcular_diametro(solini)
    custo_atual = novo_custo
    for i in range(0, 2):
        if display: print(f"\nExec {i} ->> PERCORRENDO CONJUNTO SOLUÇÃO... Custo atual:", custo_atual)
        for k, A in enumerate(solini):
            vertice = A[i]                
            grau = f.grau_do_vertice(vertice, solini)
            if display: 
                print("-"*60)
                print(f"Vértice: {vertice} Pos {k}: Aresta-{A} --> Grau de {vertice}: {grau}")
            
            # Verificando apenas nós folhas
            if grau == 1:
                # Verficiar se já é a melhor conexão usada...
                melhorA = f.melhor_conexao(MATRIZ, vertice)
                if display: print(f"Melhor opção para {vertice} é: {melhorA}")
                if melhorA[2] == A[2]:
                    if display: print("Melhor opção já está selecionada")
                    pass
                else:
                    if display: print("Trocar... Verificar se é uma árvore válidade e o Diâmetro")
                    Aanterior = solini[k]
                    solini[k] = melhorA
                    # trocar_aresta(k, melhorA, solini)
                    # Verifica se é uma árvore
                    if f.is_valid_tree(solini):
                        # verifica o diametro
                        novo_custo, novo_D = f.calcular_diametro(solini)
                        if novo_custo < custo_atual and novo_D == D:
                            custo_atual = novo_custo
                            if display: print("novo_custo:", novo_custo, "Diâmetro::", novo_D)
                            mudancas_aceitas+=1                     
                        else:
                            # desfaz_troca(A, solini)
                            solini[k] = Aanterior
                    else:
                        # desfaz_troca(A, solini)
                        solini[k] = Aanterior
                if display: print("Estado atual: ", novo_custo, novo_D)

    if display: print(f"Nº de arestas: {len(solini)} - É uma árvore válida? {f.is_valid_tree(solini)}")
    custo, Diam = f.calcular_diametro(solini)
    if display: print("Mudanças aceitas: ", mudancas_aceitas)
    print("Custo:", custo, "Diametro:", Diam)
    tempo_final = t.time()
    tempo_execucao = tempo_final - tempo_inicial
    tempo = round(tempo_execucao,3)
    if display: print("Tempo de execução:", tempo,"segs.")
    
    # MODIFICAR A SAIDA PARA SER O MESMO CONJUNTO DE ENTRADA - ESTABELECER UM PADRÃO...
    # return custo, Diam, solini, tempo_execucao
    return {'custo': custo, 'Di': Diam, 'lista_uvw': solini, 'niveis': [], 'tempo': tempo_execucao}

## ========================================================================================================
def remapeia_niveis(niveis, MATRIZ, display=0):
    nv = niveis.copy()
    agcmrd = []
    niv = len(nv)
    # percorrendo os níveis de baixo para cima
    for k, nivel in enumerate(reversed(nv)):    
        nk = niv-k-1
        if nk == 0:
            if len(nv[0]) > 1:
                agcmrd.append((nv[0][0], nv[0][1], MATRIZ[nv[0][0], nv[0][1]]))
        else:
            if display: print("Nivel:", nk)        
            for pos, n in enumerate(nivel):
                menor = 9999999
                if display: print(n, end="  ")
                for no in nv[nk-1]:
                    if MATRIZ[n, no] < menor and not MATRIZ[n, no] == 0:
                        menor = MATRIZ[n, no]
                        u = n
                        v = no
                if display: print(u, v, menor)
                agcmrd.append((u, v, menor))           

                # procurar melhor conexão do nó n com um da lista nesse nível

            if display: print()
            # for n in nv[nk-1]:
            #     print(n, end="  ")
            if display: print()            
    return nv, agcmrd

## ========================================================================================================
def troca_no_de_nivel(lista_nos_a_trocar, niveis, AG, MATRIZ, display=0):
    cp_niveis = niveis.copy()
    cp_AG = AG.copy()

    # Movimentação de nós não ótimos    
    quant_trocas = 0
    for n in lista_nos_a_trocar:
        origem = f.nivel_do_vertice(n, cp_niveis)
        A = f.melhor_conexao(MATRIZ, n)    
        dest = f.nivel_do_vertice(A[1], cp_niveis)
        # print(f"O nó {n} está em nível {origem}: Sua melhor opção é com {A[1]} que está em {dest}")
        if dest > 0:
            cp_niveis[origem].remove(n)
            if origem == dest:
                cp_niveis[dest-1].append(n)
            else:
                cp_niveis[dest].append(n)                
            quant_trocas+=1
    print(f"Trocas realizadas: {quant_trocas}")
    cp_niveis, cp_AG = remapeia_niveis(cp_niveis, MATRIZ)

    print(cp_niveis)
    print(niveis)


    if f.is_valid_tree(cp_AG):
        return cp_niveis, cp_AG

    else: 
        print("Árvore inválida gerada - Retornar Backup")
        return niveis, AG



## ========================================================================================================
# ANALISANDO UMA LISTA DE ARESTAS - UVW e VERIFICANDO AS CONEXÕES ÓTIMAS
def verifica_e_gera_lista_de_arestas_otimas(MATRIZ, lista_uvw, display=0):
    cV = []
    # Criar um conjunto de todos os nós do grafo.
    for k, v in enumerate(MATRIZ):
        cV.append(k)

    nos_otimos = []
    are_otimas = []
    arestas_nao_otimas = []
    nos_nao_otimos = []
    ### ANALISADOR DE ARESTAS ÓTIMAS.
    for k, A in enumerate(lista_uvw):
        if display: print(f"Analisando: ({A[0]}--{A[1]}: {A[2]})")
        aresta_verificada = (f.melhor_conexao(MATRIZ, A[0]))
        if A[1] == aresta_verificada[1]:
            if display: print("ótima")
            are_otimas.append((A[0], A[1]))
            nos_otimos.append(A[0])
            nos_otimos.append(A[1])
        else:
            arestas_nao_otimas.append((A[0], A[1]))
        
    # Criando lista de nós não ótimos...        
    for v in cV:
        if v not in nos_otimos:
            nos_nao_otimos.append(v)
    print(f"De {len(lista_uvw)}, {len(are_otimas)} ótimas e {len(arestas_nao_otimas)} = {(len(are_otimas)/len(lista_uvw)*100):.3f}%") 
    return are_otimas, nos_otimos, arestas_nao_otimas, nos_nao_otimos

import random
def sorteio_n_elementos_de_uma_lista(lista, n):
    if n > len(lista):
        raise ValueError("A quantidade solicitada é maior do que o tamanho da lista.")    
    return random.sample(lista, n)