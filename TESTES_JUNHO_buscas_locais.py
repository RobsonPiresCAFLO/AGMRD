# %%
import a_CARREGAR_LOTE_SOLUCOES_INICIAIS_PARA_ILS as Bout
import funcoes as f
import plotar_grafos_niveis as gn
import buscas_locais as ils
import time as t
import robson as ils2

# %%
def tempo_agora(formato='%Y-%m-%d_%H.%M.%S'):
    from datetime import datetime
    # Obter a data e hora atuais
    agora = datetime.now()
    # Formatar a data e hora como uma string
    data_hora_atual = agora.strftime(formato)
    # Mostrar a string formatada    
    return data_hora_atual

# %%
path = "instancias\\euclidianas\\"
instancia = Bout.instancias[10]
resultado = 1

arquivo = instancia[0]
D = instancia[3]
otimo = instancia[4]

dados = Bout.carrega_dados_instancia(arquivo, resultado)

print(instancia)
print(dados)

MATRIZ, lista_uvw_completo, nV, D = f.ler_grafo_de_arquivo_lista_uvw(path+arquivo)

# %% [markdown]
# # Selecionando Instâncias

# %%
instancias = [
['c_v50_d5_1.txt', 50, 1225, 5, 7.6],
['c_v50_d5_2.txt', 50, 1225, 5, 7.68],
['c_v50_d5_3.txt', 50, 1225, 5, 7.24],
['c_v50_d5_4.txt', 50, 1225, 5, 6.59],
['c_v50_d5_5.txt', 50, 1225, 5, 7.32],
['c_v70_d7_1.txt', 70, 2415, 7, 7.23],
['c_v70_d7_2.txt', 70, 2415, 7, 7.12],
['c_v70_d7_3.txt', 70, 2415, 7, 6.99],
['c_v70_d7_4.txt', 70, 2415, 7, 7.52],
['c_v70_d7_5.txt', 70, 2415, 7, 7.27],
['c_v100_d10_1.txt', 100, 4950, 10, 7.76],
['c_v100_d10_2.txt', 100, 4950, 10, 7.85],
['c_v100_d10_3.txt', 100, 4950, 10, 7.9],
['c_v100_d10_4.txt', 100, 4950, 10, 7.98],
['c_v100_d10_5.txt', 100, 4950, 10, 8.16],
['c_v250_d15_1.txt', 250, 32125, 15, 12.3],
['c_v250_d15_2.txt', 250, 32125, 15, 12.02],
['c_v250_d15_3.txt', 250, 32125, 15, 12.04],
['c_v250_d15_4.txt', 250, 32125, 15, 12.51],
['c_v250_d15_5.txt', 250, 32125, 15, 12.28],
['c_v500_d20_1.txt', 500, 124750, 20, 16.97],
['c_v500_d20_2.txt', 500, 124750, 20, 16.88],
['c_v500_d20_3.txt', 500, 124750, 20, 16.98],
['c_v500_d20_4.txt', 500, 124750, 20, 16.99],
['c_v500_d20_5.txt', 500, 124750, 20, 16.57],
]


# %%
def checagem_nos(lista_nos, quant_nos):
    cont = 0
    for i in range(quant_nos):
        if i in lista_nos:            
            cont+=1
        else:
            print(i, end=", ")
    print(cont)

# %%
# Carregando dados com  saida do BRKGa
niveis = dados['NIVEIS'].copy()
arvore = dados['AGRD'].copy()

checagem_nos(dados['CHAVES'], 100)

def checar_nos_niveis(niveis, quant_nos):
    teste = False
    soma = 0
    for k, nivel in enumerate(niveis):
        soma+=len(nivel)
        print(k, ":", nivel)
    print(soma)
    if soma == quant_nos:
        teste = True

    return teste

print(checar_nos_niveis(niveis, 100))



# %% [markdown]
# # Def. Func. Buscal Local - **ILS** (Iterated Local Search)
# Definição da Função ILS com as sub-funções de movimentações rodando internamente

# %%
# Backup---
# def ILS(MATRIZ, D, arvore, niveis, instancia, tentativas, display=0):
#     tempo_inicial = t.time()
#     print("Custo Inicial:", f.calcular_custo(arvore))
#     for n in range(tentativas):
#         print("ILS - ITERAÇÃO: ============================= ", n+1)
#         # MOTIVMENTAÇÃO 3
#         AO, NO, ANO, NNO = ils.verifica_e_gera_lista_de_arestas_otimas(MATRIZ, arvore, 0)
#         # print(len(NNO), NNO, end=" ")

#         nos_atrocar_sorteados = ils.sorteio_n_elementos_de_uma_lista(NNO, 1)
#         # print("Sorteados:", nos_atrocar_sorteados)

#         # REALIZANDO TROCA DE NÓS DE NÍVEL DE UMA LISTA
#         niveis, arvore = ils.troca_no_de_nivel(nos_atrocar_sorteados, niveis, arvore, MATRIZ)

        
#         # SOL = ils.remapeia_niveis(niveis, MATRIZ, 0)
#         # arvore = SOL[1].copy()
#         f.calcular_custo(arvore)
#         for _ in range(10):
#             # MOVIMENTAÇÃO 1
#             SOL = ils.child_node_swap(MATRIZ, D, arvore, niveis, 0)
#             arvore = SOL['lista_uvw'].copy()
#             niveis = SOL['niveis'].copy()
            
#         for _ in range(10):
#             # MOTIVMENTAÇÃO 2
#             SOL = ils.busca_local_por_lista_uvw(MATRIZ, D, arvore, 0)
#             arvore = SOL['lista_uvw'].copy()        

#     custo = f.calcular_custo(arvore)
#     print("Custo Final:", custo)
#     tempo_final = t.time()
#     tempo_execucao = tempo_final - tempo_inicial
#     tempo = round(tempo_execucao,3)
#     return arvore, niveis, custo, tempo_execucao

# %%
def ILS(MATRIZ, D, arvore, niveis, instancia, tentativas, display=0):
    tempo_inicial = t.time()
    print("Custo Inicial:", f.calcular_custo(arvore))
    for n in range(tentativas):
        print(f"ILS - ITERAÇÃO: {instancia}=============================  {n+1} de {tentativas}")
       
        for _ in range(tentativas*30):
            arvore, niveis = ils2.opt_1(arvore, niveis, MATRIZ, D)
        
        for _ in range(tentativas*30):
            arvore, niveis = ils2.adocao_sub_arvore(arvore, niveis, MATRIZ, D)
        
        # MOTIVMENTAÇÃO 3
        AO, NO, ANO, NNO = ils.verifica_e_gera_lista_de_arestas_otimas(MATRIZ, arvore, 0)
        # print(len(NNO), NNO, end=" ")

        nos_atrocar_sorteados = ils.sorteio_n_elementos_de_uma_lista(NNO, 1)
        # print("Sorteados:", nos_atrocar_sorteados)

        # REALIZANDO TROCA DE NÓS DE NÍVEL DE UMA LISTA
        # niveis, arvore = ils.troca_no_de_nivel(nos_atrocar_sorteados, niveis, arvore, MATRIZ)

        # SOL = ils.remapeia_niveis(niveis, MATRIZ, 0)
        # arvore = SOL[1].copy()
        f.calcular_custo(arvore)
        for _ in range(10):
            # MOVIMENTAÇÃO 1
            SOL = ils.child_node_swap(MATRIZ, D, arvore, niveis, 0)
            arvore = SOL['lista_uvw'].copy()
            niveis = SOL['niveis'].copy()
            
        for _ in range(10):
            # MOTIVMENTAÇÃO 2
            SOL = ils.busca_local_por_lista_uvw(MATRIZ, D, arvore, 0)
            arvore = SOL['lista_uvw'].copy()        

    custo = f.calcular_custo(arvore)
    print("Custo Final:", custo)
    tempo_final = t.time()
    tempo_execucao = tempo_final - tempo_inicial
    tempo = round(tempo_execucao,3)
    return arvore, niveis, custo, tempo_execucao

# %%
# gn.plotar_arvore_niveis_centralizada(DADOS['AGRD'], DADOS['NIVEIS'],  [], [], 'blue', 1, 650, f"{DADOS['INSTANCIA']}  Custo = {DADOS['CUSTO']:4.4f}", 15)
# AO, NO, ANO, NNO = f.verifica_e_gera_lista_de_arestas_otimas(MATRIZ, Ax)
# gn.plotar_arvore_niveis_centralizada(Ax, Nx,  NO, AO, 'blue', 1, 650, f"{f.calcular_diametro(Ax)}", 15)


# %%


# %% [markdown]
# # **Execução da ILS - instâncias selecionadas!**

# %%
SOLS = [1, 2, 3, 4, 5]
tentativas = 15
RESULTADOS = []

for instancia in instancias:    
    print('='*120)
    print(instancia)
    print('='*120)
    RESULTADOS_INSTANCIA = []
    for sol_num in SOLS:
        DADOS = Bout.carrega_dados_instancia(instancia[0], sol_num)        
        MATRIZ, lista_uvw_completo, nV, D = f.ler_grafo_de_arquivo_lista_uvw(path + DADOS['INSTANCIA'])
        niveis = DADOS['NIVEIS'].copy()
        arvore = DADOS['AGRD'].copy()

        ####### EXECUTANDO ILS =============================================================
        arvore, niveis, custo, tempo = ILS(MATRIZ, D, arvore, niveis, instancia, tentativas)
        ####### EXECUTANDO ILS =============================================================
        
        
        RESULTADOS_INSTANCIA.append((instancia, custo, DADOS['CUSTO'], tempo, niveis, arvore))

    #Odenação pelo melhor resultado alcançado.
    RESULTADOS_INSTANCIA = sorted(RESULTADOS_INSTANCIA, key=lambda x: x[1])
    RESULTADOS.append(RESULTADOS_INSTANCIA[0])    

# RESULTADO FINAL
arquivo = f"ILS_{tempo_agora('%Y-%m-%d-%H%M%S')}.txt"
texto = f"Instância\tÓtimo\tILS\tBRKGA+\tTempo\tNiveis\tAGRD\n" 
for l in RESULTADOS:
    texto+= (f"{l[0][0][:-4]}\t {l[0][4]:0.3f}\t {l[1]:0.4f}\t{l[2]:0.4f} \t{l[3]:0.2f} \tN: {l[4]}\tAG: {l[5]}\n")
print(texto)

# %% [markdown]
# ### **Melhor resultado**

# %%
# GERANDO RELATÓRIO EM ARQUVO DE TEXTO
arquivo = f"ILS_{tempo_agora('%Y-%m-%d-%H%M%S')}.txt"
texto = f"Instância\tÓtimo\tILS\tBRKGA+\tTempo\tNiveis\tAGRD\n" 
for l in RESULTADOS:
    texto+= (f"{l[0][0][:-4]}\t {l[0][4]:0.3f}\t {l[1]:0.4f}\t{l[2]:0.4f} \t{l[3]:0.2f} \tN: {l[4]}\tAG: {l[5]}\n")
print(texto)
## # # Salvar resultados em um arquivo de texto
f.salvar_dados_em_texto(texto, f"output\{arquivo}")

# %%
# verificando resultados válidos
for grafo in RESULTADOS:
    niveis = grafo[4]
    arvore = grafo[5]
    custo = grafo[1]
    print(checar_nos_niveis(niveis, grafo[0][1]))
    # f.mostra_arvore_diametro_e_custo(arvore, 0)
    print("Custo:", custo)
    # f.plotar_grafo_niveis(niveis, arvore)

# %%
# soma = 0
# for k, nivel in enumerate(niveis):
#     print(f"Nivel: {k}, Quant. Nós: {len(nivel)} {nivel}")
#     soma+=len(nivel)
# print(soma)    

# # %%
# NR, AGR = ils.remapeia_niveis(niveis, MATRIZ)

# AO, NO, ANO, NNO = f.verifica_e_gera_lista_de_arestas_otimas(MATRIZ, arvore)
# gn.plotar_arvore_niveis_centralizada(arvore, niveis,  NO, AO, 'blue', 1, 650, f"{instancia}  Custo = {custo:4.4f}", 15)
# # gn.plotar_arvore_niveis_centralizada(arvore, niveis,  NO, ANO, 'red', 1, 650, f"{instancia}  Custo = {custo:4.4f}", 15)

# # %%
# # Backup da Solução Inicial Após ILS
# NAG = arvore.copy()
# NN = niveis.copy()
# AO, NO, ANO, NNO = verifica_e_gera_lista_de_arestas_otimas(MATRIZ, arvore, 0)
# print(len(NNO), NNO, end=" ")

# %% [markdown]
# # Buscando Novas Movimentações

# # %%
# for A in ANO:
#     print("Sugestao de troca: ", A, end=" ---->>> ")
#     print(f.melhor_conexao(MATRIZ, A[0]), end="   e    ")
#     print(f.melhor_conexao(MATRIZ, A[1]))

# %% [markdown]
# # Trocar **nós não ótimos** para nível acima, 
# caso não esteja em N0 e remapear

# %%
import random
def sorteio_n_elementos_de_uma_lista(lista, n):
    if n > len(lista):
        raise ValueError("A quantidade solicitada é maior do que o tamanho da lista.")    
    return random.sample(lista, n)

# %%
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

# # %%
# print(f.calcular_diametro(A))
# AOx, NOx, ANOx, NNOx = verifica_e_gera_lista_de_arestas_otimas(MATRIZ, A, 0)
# print(NNOx)
# f.melhores_conexcoes_no(MATRIZ, 79, 0.1)


# %% [markdown]
# # Troca nó de nível

# %%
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
    cp_niveis, cp_AG = ils.remapeia_niveis(cp_niveis, MATRIZ)

    print(cp_niveis)
    print(niveis)


    if f.is_valid_tree(cp_AG):
        return cp_niveis, cp_AG

    else: 
        print("Árvore inválida gerada - Retornar Backup")
        return niveis, AG

# %%
# N = niveis.copy()
# A = arvore.copy()
# f.is_valid_tree(A)
# f.calcular_diametro(A)

# %% [markdown]
# ### **Executando Movimentação**

# %%
# AO, NO, ANO, NNO = verifica_e_gera_lista_de_arestas_otimas(MATRIZ, A, 0)
# print(len(NNO), NNO, end=" ")

nos_atrocar_sorteados = sorteio_n_elementos_de_uma_lista(NNO, 1)
print("Sorteados:", nos_atrocar_sorteados)

# REALIZANDO TROCA DE NÓS DE NÍVEL DE UMA LISTA
# N, A = troca_no_de_nivel(nos_atrocar_sorteados, N, A, MATRIZ)
# print(f.calcular_diametro(A))
# f.is_valid_tree(A)

# FAZ BUSCA LOCAL NA ÁRVORE COM TROCA DE NÓ
# A, N, custo, tempo = ILS(MATRIZ, D, A, N, instancia, 3)
#   return arvore, niveis, custo, tempo_execucao

# AO, NO, ANO, NNO = verifica_e_gera_lista_de_arestas_otimas(MATRIZ, A, 0)
# f.is_valid_tree(A)

# %%
# f.mostrar_grafo_uvw(NAG)
# f.list_uvw_to_graphOnLine(NAG)
# ct, Di = f.calcular_diametro(A)


# texto_segunda_linha = f"{instancia[0]}    Custo = {ct}   D = {Di}"
# gn.plotar_arvore_niveis_centralizada(A, N,  NO, AO, 'blue', True, 650, f"{instancia}  Custo = {custo:4.4f}", 15)


# %%
# Testes avulsos
# x = 17
# # f.melhores_conexcoes_no(MATRIZ, x, 0.05)
# f.melhores_conexcoes_no(MATRIZ, x, 0.1)

# %% [markdown]
# # Troca de Nível

# %%
def troca_niveis(orig, dest, MATRIZ, niveis, display=0):    
    nivel_aux = niveis_copia[orig].copy()
    niveis_copia[orig] = niveis_copia[dest].copy()
    niveis_copia[dest] = nivel_aux.copy()
    N, AG = ils.remapeia_niveis(niveis_copia, MATRIZ, 0)
    if display:
        for k, nivel in enumerate(niveis_copia):
            print(k, nivel)       
    ct, Di = f.calcular_diametro(AG)
    return N, AG, ct, Di

# %%
# N, AG, ct, Di = troca_niveis(4, 5, MATRIZ, niveis, 1)
# AO, NO, ANO, NNO = f.verifica_e_gera_lista_de_arestas_otimas(MATRIZ, AG, 0)
# texto_segunda_linha = f"{instancia[0]}    Custo = {ct}   D = {Di}"
# gn.plotar_arvore_niveis_centralizada(AG, N,  NO, AO, 'blue', True, 450, texto_segunda_linha, 12)
# Z = ILS(MATRIZ, D, AG, N, instancia, 5)

# %% [markdown]
# # **1-opt**
# Soluções na vizinhança **1-opt** são obtidas através da substituição de uma aresta de uma árvore viável por uma outra inicialmente fora da solução.
# 
# * A retirada de uma aresta de uma solução quebra a árvore inicial em duas sub-árvores. 
# * A que contém a raiz da árvore inicial é chamada nesta tese de árvore principal e a outra de árvore secundária. 
# * As arestas candidatas a reconectarem essas duas sub-árvores são apenas aquelas que possuem uma extremidade como raiz da árvore secundária e a outra pode ser qualquer nó da árvore principal. 
# * Dentre todas as arestas candidatas a substituir a aresta eliminada, escolhe-se aquela que gera a maior redução no valor do custo da solução e cuja inclusão mantém a viabilidade da solução.

# %%
# # 1 Ordenar a lista de arestas por ordem de peso
# arvore = sorted(arvore, key=lambda x: x[2], reverse=1)

# # 2 Arestas ordenadas fora da solução
# lista_uvw_completo = sorted(lista_uvw_completo, key=lambda x: x[2], reverse=1)

# #3 Lista de arestas ordenadas fora da solução
# arestas_fora = []
# for A in lista_uvw_completo:
#     for Ain in arvore:
#         if Ain not in lista_uvw_completo:
#             arestas_fora.append(Ain)

# arestas_fora = sorted(arestas_fora, key=lambda x: x[2])
# print(len(arestas_fora), arestas_fora)


