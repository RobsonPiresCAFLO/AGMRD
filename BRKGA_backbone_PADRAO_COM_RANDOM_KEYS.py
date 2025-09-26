# Importação de subrotinas para auxiliar no código principal
import funcoes as f
import crossover as cx
import networkx as nx
import time

import sys

display = False
criar_arquivo_png = False


### ================================================================== ###
###         SUB-FUNÇÕES DO BRKGA - LEVA AS RANDOM KEYS ATÉ O FINAL
### ================================================================== ###

def random_keys(cV, display=0):
    random_keys = []
    if display: print("\nGerando chaves aleatórias:")
    for chave, valor in enumerate(cV):
        num_aleatorio = round(f.random.random(),3)  # Usando apenas 3 casas decimais... 
        random_keys.append(num_aleatorio)
        if display: print(f"{chave}: {num_aleatorio}")
    # ordenando...
    vetor_ordenado = sorted(enumerate(random_keys), key=lambda x: x[1])
    if display: print("\nOrdenando crescentemente as chaves pelos valores:")
    chaves_sorteadas = []
    for chave, valor in vetor_ordenado:
        if display: print(f"{chave}: {valor}")
        chaves_sorteadas.append((chave, valor))
    return chaves_sorteadas


def gerar_individuo(MATRIZ):
    indv = random_keys(MATRIZ)
    return indv

# DECODER QUE LEVA RANDOM KEYS - MODELO DE BACKBONE D+1
def decoder(D, chaves_sorteadas, MATRIX, display=0):
    nV = len(MATRIX)
    backbone = []       # Será um conjunto de arestas no formato (u, v, peso)
    backbone_nos = []   
    individuo = []
    custo = 0
    # custo_diametro = 0
    if D == 0 or nV < 2:
        print(f"Não é possível gerar uma AG com este diâmetro = {D} e o número de vértices < 2")    
    else:
        for i in range(0, D+1):
            j = i+1
            if display: print(chaves_sorteadas[i],end=' ')
            backbone_nos.append(chaves_sorteadas[i])
            if j != D+1 and MATRIX[i][j] != 0:
                backbone.append((chaves_sorteadas[i][0], chaves_sorteadas[j][0], MATRIX[chaves_sorteadas[i][0]][chaves_sorteadas[j][0]]))
        
        if display: 
            print("\nDiâmetro estabelecido: ", D)
            print(f"Chaves Sorteadas:  {len(chaves_sorteadas)} ->> {chaves_sorteadas}")
            print(f"Nós do  Backbone:  {D+1} ->> {backbone_nos}")
            print(f"Arestas do Backbone: {D} ->> {backbone}")

        # DEFININDO CENTRO DO BACKBONE
        if D%2: #ímpar - Escolher uma aresta central do backbone --- pegar a de menor peso???        
            centro = int(len(backbone)/2)+1
            if display: print(f"Centro: {centro}: Aresta: {backbone[centro-1]}" )
            # print(f"Vértices conectáveis: {backbone[centro-2][0]}, {backbone[centro][1]}")    
        else:
            centro = int((len(backbone)+1)/2)
            if display: print(f"Vértice central é: {chaves_sorteadas[centro]}")

        nos_bloqueados = []
        nos_bloqueados.append(backbone_nos[0])
        nos_bloqueados.append(backbone_nos[len(backbone_nos)-1])
        if display: print("Nós bloqueados (extemidades do backbone): ", nos_bloqueados)


        # Conjunto de vértices fora do Backbone
        R = (nV)-(D+1) # Número de vértices restantes...
        if display: print(f"Nós fora do Backbone: {R}")
        nos_restantes = []
        for restantes in range(D+1, nV):
            nos_restantes.append(chaves_sorteadas[restantes])
            # print(restantes, MATRIX[restantes],end=" ")
            if display: print(chaves_sorteadas[restantes],end=" ")

        # print("")
        infinito = 9999999

        individuo = backbone.copy()
        u = 0
        v = 0
        # print("Nós restantes: ", nos_restantes)
        
        for i in nos_restantes:
            menor = infinito
            for j in backbone_nos:
                if MATRIX[i[0]][j[0]] != 0 and j[0] not in Nchaves(nos_bloqueados):
                    if MATRIX[i[0]][j[0]] < menor:
                        menor = MATRIX[i[0]][j[0]]
                        u = i[0]
                        v = j[0]
                    if display: print(f"{i[0]},{j[0]}: {MATRIX[i[0]][j[0]]}")
            if display: print(f"Menor: ({u}--{v}): {menor}")
            individuo.append((u, v, menor))

        if display: print(individuo)
        CDi, Di = f.calcular_diametro(individuo)
        custo = round(f.calcular_custo(individuo),3)
    if display:        
        print("Nº de vértices:", nV)
        print("Nº de Arestas da AG:",len(individuo))
        # print("Custo do Diâmetro = ", custo_diametro)
        print("Individuo: (Sol. viável)", individuo)
        print("Custo da Árvore Geradora = ", custo)
    # return individuo, backbone, diametro, custo_diametro, custo
    # return individuo, custo #, chaves_sorteadas
    # retornar o indivíduo como dicionário
    dic_indviduo = {"chaves": chaves_sorteadas, "AG": individuo, "custo": custo, "Di": Di, "apt": 0 }
    return dic_indviduo
    

# ISOLANDO AS CHAVES DOS ÍNDICES ALEATÓRIOS...
def Nchaves(chaves):
    nos = []
    for n in chaves:
        nos.append(n[0])
    return nos


def inicializa_populacao(Npop, MATRIZ, display=0):
    if display: print(f">>> INCIALIZANDO POPULAÇÃO = {Npop} indivíduos")
    P = []
    for i in range(0, Npop):
        indv = gerar_individuo(MATRIZ)
        if display: print(indv)        
        P.append(indv)
    if display: print("População incializada com sucesso -",Npop, "indivíduos gerados")
    return P

def fitness(custo, Di, D, ciclo, earvore):
    aval = 0
    if ciclo:
        custo+=600
    if not earvore:
        custo+=500
    if custo != 0:        
        aval+=custo
        if D != Di:  #penalização por estar fora do diametro
            aval+=300
    else:
        aval = 750
    return aval

# RECEBE A POPULAÇÃO EM FORMATO DE Chaves, decodifica, avalia e ordena, retornando vetor de achevs ordenadas.
def avalia_populacao(P, D, MATRIZ, display=0):  
    # if display: print(f"Avaliando a População - {len(P)} indivíduos")
    num = len(MATRIZ)    
    somatorio = 0
    Paval = []
    # print("\n>>>> Avaliando População P", len(P), "cromossomos")
    
    for i in P:
        # print("\n", i)
        Iaval = decoder(D, i, MATRIZ, 0)
        Paval.append(Iaval)
        
        # # Verifica se as arestas informadas do grafo formam ciclo e se é uma árvore válida.
        # caminho_uv, custo = f.list_uvw_to_uv(Iaval["AG"])
        # ciclo, earvore = f.verifica_grafo(caminho_uv, num)   
        
        # Iaval["custo"] = round(fitness(custo, Iaval["Di"], D, ciclo, earvore),4)
        somatorio+=Iaval["custo"]   
        # print(i['chaves'], i['custo'])     
        
    
    # # Atualizando novamente a aptidão...    
    # # ordenando...
    Paval = sorted(Paval, key=lambda x: x["custo"])
    PopChavesOrdenadas = []
    PopAptOrdenada = []
    melhor_da_geracao = Paval[0]["custo"]
    
    for i in Paval:
        PopChavesOrdenadas.append((i["chaves"]))        
        PopAptOrdenada.append((i["custo"]))        
        # if display: print(i['custo'])   ## print(i['chaves'],
    
    # print("População avaliada com sucesso!\n")
    # return PopChavesOrdenadas, Paval, somatorio
    return PopChavesOrdenadas, PopAptOrdenada, melhor_da_geracao

def particiona_pulacao(P, Ne, display=0):     # Elite(Pe) e Não-Elite(P - Pe)
    # Selecionar Pe (População Elite  entre 10% e 25% da População P)
    Pe = []
    PeN = round(len(P)*Ne)
    if display: print("\nParticionando População...")
    if display: print(f"Pegar os {PeN} melhores indivíduos para o Conjunto Pe (Pop. Elite)")

    # Separando Pe de P. ----------------------------------------------------------------
    Pe = P[:PeN]
    P = P[PeN:]

    # for IPe in Pe:
    for chave, IPe in enumerate(Pe):
        if display: print(IPe)
        # arvore, custo = f.list_uvw_to_uv(IPe['AG'])
        # if display: f.mostrar_grafo(MATRIZ, arvore, D, IPe['Di'], custo, "Pe." + str(chave), criar_arquivo_png)
    #     f.verifica_grafo(arvore, nV)

    if display: 
        print('\n')
        # for IP in P:
        for chave, IP in enumerate(P):
            print(IP)
            # arvore, custo = f.list_uvw_to_uv(IP['AG'])
            # if display: f.mostrar_grafo(MATRIZ, arvore, D, IP['Di'], custo, "P." + str(chave), criar_arquivo_png)
        #     f.verifica_grafo(arvore, nV)
    
    
    if display: print(f"População atual particionada!\n{len(Pe)} Elites\n{len(P)} Pop Geral")
    return Pe, P

import random
def trocar_elemento_aleatorio(lista):
    # Verifique se a lista não está vazia
    if not lista:
        return lista
        print("Não é uma lista")

    # Escolha aleatoriamente um índice na lista
    indice_aleatorio = random.randint(0, len(lista) - 1)

    # Escolha aleatoriamente um novo índice diferente do índice atual
    novo_indice = random.randint(0, len(lista) - 2)
    if novo_indice >= indice_aleatorio:
        novo_indice += 1

    # Troque os elementos nas posições escolhidas
    lista[indice_aleatorio], lista[novo_indice] = lista[novo_indice], lista[indice_aleatorio]


# Percentual de Mutação deve estar em 0 e 1: Ex: 0.2 = 20% dos genes.
# É sugerido usar um valor abaixo de 5%
def mutacao(individuo, perc_mutacao, display=0):
    mutante = individuo.copy()
    tamanho = len(mutante)
    quant_mutar = round(tamanho*perc_mutacao)
    if display: print("Genes modificados:", quant_mutar)
    for i in range(0, quant_mutar):
        trocar_elemento_aleatorio(mutante)
        
    return mutante

# MUTAÇÃO DE BACKBONE
# Percentual de Mutação deve estar em 0 e 1: Ex: 0.2 = 20% dos genes.
# É sugerido usar um valor abaixo de 5%
def mutacao_de_backbone(individuo, perc_mutacao, D, display=0):
    mutante = individuo.copy()
    tamanho = len(mutante)
    quant_mutar = round(tamanho*perc_mutacao)
    if display: print("Genes modificados:", quant_mutar)
    for i in range(0, quant_mutar):
        trocar_elemento_do_backbone(mutante, D)
        
    return mutante

def trocar_elemento_do_backbone(lista, D):
    # Verifique se a lista não está vazia
    if not lista:
        return lista
        print("Não é uma lista")

    # Escolha aleatoriamente um índice na lista
    indice_aleatorio = random.randint(0, D)

    # Escolha aleatoriamente um novo índice diferente do índice atual
    novo_indice = random.randint(0, D)
    if novo_indice == indice_aleatorio and not indice_aleatorio == D:
        novo_indice+=1
    else:
        novo_indice-=1

    # Troque os elementos nas posições escolhidas
    lista[indice_aleatorio], lista[novo_indice] = lista[novo_indice], lista[indice_aleatorio]

def mutacao_evolutiva(indv, D, matrix, quant_tentativas, percMut, display=0):
    I = decoder(D, indv, matrix)
    Xmelhoras = 0
    tentativas = 0   
    melhor = I 
    while quant_tentativas > tentativas:
        perc = percMut
        # mutante = mutacao(indv, perc)
        mutante = mutacao_de_backbone(indv, percMut, D)
        X = decoder(D, mutante, matrix)
        if X['custo'] < melhor['custo']:            
            melhor = X
            if display: print(X['custo'])
            Xmelhoras+=1
        # print(mutante)
        tentativas+=1
        # melhora = melhor['custo']/I['custo']
    if display: print(f"Tentou {tentativas} vezes e melhorou {Xmelhoras} - De {I['custo']} para {melhor['custo']}")
    return melhor['chaves']

def gerar_mutantes(P, Nm, PerGenes, display=0):	  # Gere o conjunto de Mutantes Pm
  Qm = round(len(P)*Nm)
  if display: print(f"\nGerando População Mutante:", Qm,"indivíduos")  
  Pm = []
  for i in range(0, Qm):
    Pm.append(mutacao(P[i], PerGenes))
    
  if display: print(len(Pm), " Mutante gerados.")
  return Pm

def gerar_mutantes_melhores(P, Nm, PerGenes, D, matrix, tentativas, display=0):	  # Gere o conjunto de Mutantes Pm
  Qm = round(len(P)*Nm)
  if display: print(f"\nGerando População Mutante:", Qm,"indivíduos")  
  Pm = []
  for i in range(0, Qm):
    Pm.append(mutacao_evolutiva(P[i], D, matrix, tentativas, PerGenes))
    # Pm.append(mutacao(P[i], PerGenes))              
    
  if display: print(len(Pm), " Mutante gerados.")
  return Pm

import crossover as cx
# OPERAÇÕES DE CRUZAMENTO PARA QUE NÃO HAJA ANOMALIA...
# Operador:
# PMX - Partially-Mapped Crossover              pmx_crossover()
# CX  - Cycle Crossover                         cx_crossover()
# OX1 - Order Crossover 1                       ox_crossover()
# OX2 - Order based Crossover                   ox2_crossover()
# POS - Position Based Crossover                pos_crossover()
# ER  - Genetic edge recombination crossover    edge_recombination_crossover()
# EAX - Edge Assembly Crossover                 eax_crossover(parent1, parent2, distance_matrix)
# #HX - Heuristic Crossover 

# ### **PUC - Cruzamento Uniforme Parametrizado**
# Usando as randomkeys que estamos armazendo nos indivíduso gerados. Dessa forma não serão feito cruzamentos inválidos. Serão baseados nas chaves.

# Cruzamento Parametrizado... 
# Entrada: 1 pai Elite, 1 Mãe da População --> Saida: 2 filhos
def PUC(Ie, Ip, HoE, display=0):
    F1 = []
    F2 = []
    if display:
        print(f"\nRealizando cruzamento parametrizado (PUC):Prob. de Herança: ({HoE}) = {HoE*100}%")
        print("Cromossomo 1:", Ie) 
        print("Cromossomo 2:", Ip)
    vetor_randomico = []
    for n in range(len(Ie)):
        sorteio = round(f.random.random(),3)
        vetor_randomico.append(sorteio)
        if display: 
            print(f"\nGENE: {n+1}")
            print("Pai1:", Ie[n][1])
            print("Pai2:", Ip[n][1]) 
            print("Sort:", sorteio )
            print("PrHe:", HoE )
        if sorteio < HoE:
            F1.append(Ie[n][1])
            F2.append(Ip[n][1])
        else:
            F1.append(Ip[n][1])
            F2.append(Ie[n][1])
        
        if display: 
            print("F1:")
            print("F2:")
            
    # ordenando...
    f1_ord = sorted(enumerate(F1), key=lambda x: x[1])
    if display: print("\nOrdenando crescentemente as chaves pelos valores:")
    chaves_sorteadas = []
    for chave, valor in f1_ord:
        if display: print(f"{chave}: {valor}")
        chaves_sorteadas.append((chave, valor))
            
    if display:
        print("P1: ",end="\t")
        for i in range(len(Ie)):            
            print(Ie[i][1],end="\t")
        print("")
        print("P2: ",end="\t")
        for i in range(len(Ie)):            
            print(Ip[i][1],end="\t")
        print("")
        print("RD: ",end="\t")
        for i in range(len(Ie)):            
            print(vetor_randomico[i],end="\t")
        print("")
        print("F1: ",end="\t")
        for i in range(len(Ie)):            
            print(F1[i],end="\t")
        print("")
        print("F2: ",end="\t")
        for i in range(len(Ie)):            
            print(F2[i],end="\t")
   
    return f1_ord
    # Ic - Indivíuo cruzado


# faz o cruzamento de um Elite com Não Elite... 
def cruzamento(Pe, P, prob_He, display=0):
    if display: print("Iniciando cruzamento de Pe com P")
    Pc = []
    for i in range(0, round(len(Pe))):	  # Para i = 1 até (P-Pe-Pm) faça    
        if display: print("Individuo", i, "de Pe")
        # f1, f2 = PUC(Pe[i], P[i], prob_He)    # Realize o Cruzamento Uniforme Parametrizado        
        f1 = PUC(Pe[i], P[i], prob_He)    # Realize o Cruzamento Uniforme Parametrizado        
        # prob_He+=1
        # f1, f2 = cx.cx_crossover(Pe[i], P[i])             # CX é mais constante dos resultados
        # f1, f2 = cx.pmx_crossover(Pe[i], P[i])            # PMX gera muitas penalizações por anomalia... vetores de saída normais.
        # f1, f2 = cx.ox_crossover(Pe[i], P[i])             # OX gera vetores incompletos, causando erros...
        # f1, f2 = cx.ox2_crossover(Pe[i], P[i])            # OX2 também gera vetores incompletos, causando erros...
        # f1, f2 = cx.pos_crossover(Pe[i], P[i])            # POS gera mais penalizações do que melhoria... vetores de saida normais.
        # f1, f2 = cx.eax_crossover(Pe[i], P[i], MATRIX)    # EAX é muito lento na execução... não apresentou resultados.
        
        Pc.append(f1)
        # Pc.append(f2)
    if display: print(f"{len(Pc)} filhos gerados!")
    return Pc


# ## Atualiza População
def atualiza_populacao(P, Pe, Pc, Pm, Npop, display=0):
    novageracao = Pe + Pm + Pc + P
    if display: 
        print("\nAtualizando população... Valor definido:", Npop)
        print(len(Pe),"indivíduos em Pe")
        print(len(Pm),"indivíduos em Pm")
        print(len(Pc),"indivíduos em Pc")
        print(len(P),"indivíduos em P")
        print(f"População atualizada! - {len(novageracao)} indivíduos \n")
    # if len(novageracao) > Npop:
    #     print("retirando indivídos exedentes e ruins")
    #     novageracao = novageracao[:Npop] # Deixando o vetor com tamanho máximo da população
    return novageracao
    


def elite_prox_geracao(Pe):      # Copie os Indivíduos do Conjunto Elite para a Próxima Geracao
    # print("\nCopiando Pe para próxima geração")
    PproxG = Pe.copy()
    # print(len(PproxG),"indivíduos Pe (Elite) copiados para a Próxima Geração\n")
    return PproxG
    


### "***  ================================================================ ***
### "***  ------        Algoritmo - Pseudocódigo do BRKGA   --------   --  ***
### "***  ================================================================ ***

def BRKGA(Npop, geracoes, Ne, Nm, Nc, percMut, prob_he, D, MATRIZ, custo_otimo=0, Dm=0):
    tempo_inicial = time.time()
    f.mostrar_data_hora()

    print("***  ------   ---------------------------------   ----- ***")
    print("***  ------   Algoritmo - Pseudocódigo do BRKGA   ----- ***") 
    print("***  ------   ---------------------------------   ----- ***")

    print(f"PARÂMETROS:")
    print(f"Tam. População: {Npop} - Gerações: {geracoes}")
    print(f"Perc. Elites: {Ne}")
    print(f"Perc. Mutantes: {Nm} - Taxa de Mutação de Genes: {percMut}")    
    print(f"Perc. Cruzados: {Nc} - Prob. de herança de um elite: {prob_he}\n")

    melhores_chaves = []
    apt_por_geracao = []
    melhores_por_geracao = []

    melhor = 999999999

    M = []
    P = []
    Pe = [] 
    Pm = []
    Pc = [] 
    Pprox = []
    ger = 0 
    otimo = False

    ### ---------------------- INICIO DO BKKGA ---------------------- ###

    # INCIALIZA A POPULAÇÃO...
    P = inicializa_populacao(Npop, MATRIZ, 0)

    # AVALIA E ORDENA A POPULAÇÃO...
    ### ATENÇÃO AQUI! ------- *** A FUNÇÃO DE AVALIAÇÃO TAMBÉM ORDENA OS CUSTOS... 
    P, aptg, Mg = avalia_populacao(P, D, MATRIZ, 1)

    melhor = Mg

    print(f"Melhor custo da População Inicial (Ger: {ger}):", melhor)

    # Para construçao do gráfico de resultados... 
    melhores_chaves.append(P[0])    # Conjunto com as chaves do melhor indivíduo da geração inicial.
    apt_por_geracao.append(aptg)    # Conjunto com valores dos Custos dos indivíduos da população inicial em ordem crescente.
    melhores_por_geracao.append(Mg) # Melhor custo da população inicial (Menor custo)

    M = decoder(D, P[0], MATRIZ, 0)
    Gm = 0

    while ger < geracoes and not otimo:
        ger+=1
        # print("-"*130,"\n ---------- >>>>  GERAÇÃO:", ger," <<<< ", f"{len(P)} indivíduos","-"*100,"\n","-"*130)
        # f.mostrar_data_hora()
        
        # PARTICIONA A POPULAÇÃO EM Pe e P.
        Pe, P = particiona_pulacao(P, Ne)       # Elite(Pe) e Não-Elite(P - Pe)

        # COPIA OS INDIVÍDUSO ELITE PARA PROX. GERAÇÃO...
        Pprox = elite_prox_geracao(Pe)         
        
        # M U T A Ç Ã O
        # Gere o conjunto de Mutantes Pm
        Pm = gerar_mutantes(P , Nm, percMut)	      
        # Pm = gerar_mutantes_melhores(P, Nm, percMut, D, MATRIZ, 20)	  # Gere o conjunto de Mutantes Pm

        # C R U Z A M E N T O
        # Gere o conjunto de filhos a partir de um elite com não elite.
        # Pc = gerar_mutantes_melhores(P, Nm, percMut*3, D, MATRIZ, 20)	  # Gere o conjunto de Mutantes Pm
        # Pc = gerar_mutantes(Pe, Nm, percMut*2)           
        Pc = cruzamento(Pe, P, prob_he)

        # ATUALIZA A POPULAÇÃO
        Pprox = []
        Pprox = atualiza_populacao(Pe, Pm, Pc, P, Npop)
        
        # Sobrescreve a geração anterior... 
        P = []
        P = Pprox.copy()
        
        # AVALIAÇÃO E ORDENA A POPULAÇÃO...
        P, aptg, Mg = avalia_populacao(P, D, MATRIZ, 1)

        # Recortando os piores indivídudos de acordo com o tamanho da população informado.
        P = P[:Npop]        

        # Registra os melhores dessa geração
        melhores_chaves.append(P[0])
        apt_por_geracao.append(aptg)
        melhores_por_geracao.append(Mg)

        # Decodificando o melhor ind da geração e verificando se é melhor. Guarda sempre os dados do melhor em "M"
        Mgk = decoder(D, P[0],MATRIZ, 0)

        # if Mg == Mgk['custo']:
        #     print(F"Mg ({Mg})==({Mgk['custo']}) Mgk Tá tudo certo! - Docoder tá correto!")
        # else:
        #     print("Ops: Mg e MgK são diferentes")
        
        # ARMAZENANDO O MELHOR INDIVÍDUO
        if  Mg < melhor:
            melhor = Mg
            M = Mgk
            Gm = ger
            print("HOUVE MELHORA!", Mg)
            f.mostrar_data_hora()
        
        # veficando se o valor ótimo foi encontrado
        if custo_otimo == melhor and melhor != 0:
            otimo = True

        # print(f">>>>> ----- MELHOR DE TODOS (M): {M['custo']} na geração {Gm}")
        # print(f">>>>> ----- Melhor Indivíduo da Geração {ger}: {Mg}")
        # print(f">>>>> ----- Melhor Indivíduo Mgk: {Mgk['custo']}")
        # print(f">>>>> ----- Chaves Indivíduo Mgk: {Mgk['chaves']}")
        
        # Incrementando a geração...
        
        

    # APÓS O CRITÉRIO DE PARADA APRESENTA OS RESULTADOS E RETORNA O MELHOR INDIVÍDUO

    print("="*120,"\n>>> *** MELHOR INDIVÍDUO FINAL *** <<<:", melhor)
    print("Gerações executadas:", ger, "--> Otimo encontrado?", otimo)
    print(":) - Melhor indviduo Solução:",">>> Custo:", round(M['custo'],3),"- Diametro:", M['Di'], ">>> Geração:", Gm, "<<< \nchaves:", M['chaves'])
    if custo_otimo: print(":D - AGM opmt. p/ referencia:",">>> Custo:", custo_otimo, "- Diametro:", Dm,"<<<","\n","="*120)

    tempo_final = time.time()
    tempo_execucao = tempo_final - tempo_inicial
    tempo = round(tempo_execucao,3)
    print("Tempo de execução:", tempo,"segs.")
    f.mostrar_data_hora()

    # Gerar um timestamp atual
    # timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # f.plotar_grafico_linhas(apt_por_geracao)
    # f.plotar_grafico_linhas_simples(melhores_por_geracao, f"D = {D} - Geração: {Gm} - Melhor custo AGCM-RD: {M['custo']}")
    # f.mostra_arvore_diametro_e_custo(M['AG'], False, 0, f"output\AGCM-RD_{timestamp}")

    # arvore, custo = f.list_uvw_to_uv(M["AG"])
    # f.mostra_arvore_diametro_e_custo(melhor['AG'])

    # f.mostrar_grafo(MATRIZ, arvore, D,"", custo, "Melhor",1)
    # print(M)
    return M, tempo



# ## **Execução em Lote** - set de instâncias e parâmetros
# LISTA DE PARÂMETROS DO BRKGA PARA INSTÂNCIAS
# Descomente o set de parâmetros a ser usado na exucação

## PARMETROS BRKGA( Npop,  geracoes,    Ne,    Nm,     Nc,   percMut,    prob_he,  D,  MATRIZ, custo_otimo=0, Dm=0):
configs = []
# configs.append([    10,        10,  0.45,  0.35,   0.20,      0.05,       0.70])
# configs.append([    50,        50,  0.40,  0.30,   0.30,      0.30,       0.70])
# configs.append([    75,        75,  0.45,  0.35,   0.30,      0.20,       0.70])
# configs.append([   100,       100,  0.40,  0.25,   0.35,      0.20,       0.70])
configs.append([   200,       200,  0.35,  0.35,   0.30,      0.30,       0.70])                
                   
# configs.append([    490,     2319,   0.36,   0.17,   0.2,    0.1,         0.68])
# configs.append([     50,       50,   0.5,    0.2,    0.2,    0.1,         0.7])
# configs.append([    150,       50,   0.5,    0.2,    0.2,    0.1,         0.7])
# configs.append([     50,      150,   0.5,    0.2,    0.2,    0.1,         0.7])
# configs.append([    200,       75,   0.5,    0.2,    0.2,    0.1,         0.7])
# configs.append([    200,       75,   0.4,    0.2,    0.2,    0.1,         0.7])
# configs.append([     75,      200,   0.4,    0.2,    0.2,    0.1,         0.7])
# configs.append([     75,      200,   0.5,    0.2,    0.2,    0.1,         0.7])
# configs.append([    200,      200,   0.5,    0.2,    0.2,    0.2,         0.7])
# configs.append([    200,      200,   0.5,    0.2,    0.2,    0.1,         0.7])
# configs.append([    490,     2319,   0.36,   0.17,   0.2,    0.1,         0.68])


# MODELO DE GRAFO APLICADO
# Descomente a linha...

instancias = [
# "c_v50_d5_1.txt",
# "c_v50_d5_2.txt",
# "c_v50_d5_3.txt",
# "c_v50_d5_4.txt",
# "c_v50_d5_5.txt",
# "c_v70_d7_1.txt",
# "c_v70_d7_2.txt",
# "c_v70_d7_3.txt",
# "c_v70_d7_4.txt",
# "c_v70_d7_5.txt",
# "c_v100_d10_1.txt",
# "c_v100_d10_2.txt",
# "c_v100_d10_3.txt",
# "c_v100_d10_4.txt",
# "c_v100_d10_5.txt",
# "c_v250_d15_1.txt",
# "c_v250_d15_2.txt",
# "c_v250_d15_3.txt",
# "c_v250_d15_4.txt",
# "c_v250_d15_5.txt",
"c_v500_d20_1.txt",
"c_v500_d20_2.txt",
"c_v500_d20_3.txt",
"c_v500_d20_4.txt",
"c_v500_d20_5.txt",
]

Q = 20
relatorio = []

# # **EXECUÇÃO EM LOTE**
path = 'instancias\euclidianas\\' 
for instancia in instancias:
    print("="*120)
    print("ARQUIVO: ", instancia)
    arquivo = path + instancia
    grafo_nx, lista_uvw, nV, D = f.ler_grafo_de_arquivo_lista_uvw(arquivo)
    MATRIZ = f.converte_lista_em_matriz(grafo_nx)
    
    for N in range(Q):
        print("")
        print("="*120)
        print("INSTÂNCIA:", instancia, "EXECUÇÃO:", N+1)
        print("="*120)
        for P in configs:
            print(f"Parâmetros do BRGKA:--->>> Npop={P[0]}, geracoes={P[1]}, Ne={P[2]}, Nm={P[3]}, Nc={P[4]}, percMut={P[5]}, prob_He={P[6]}" )
            # SOLUCAO = BRKGA(Npop, geracoes, Ne, Nm, Nc, percMut, prob_He, D, MATRIZ)
            SOLUCAO = BRKGA(P[0], P[1], P[2], P[3], P[4], P[5], P[6], D, MATRIZ)

            ## ## Obtendo o tamanho da variável em bytes
            tamanho = sys.getsizeof(SOLUCAO)
            print("Tamanho da variável:", tamanho, "bytes")
            texto_relatorio = fR"{instancia}\tExec:{N+1:02}\tCusto: {SOLUCAO[0]['custo']:.4f}\tTempo exec: {SOLUCAO[1]:.3f}\tTam.: {tamanho} Bytes"
            relatorio.append(texto_relatorio)
            print(texto_relatorio)

    print("INSTANCIA:", instancia, "FINALIZADA\n\n")


    for linha in relatorio:
        print(linha)
    f.salvar_dados_em_texto(relatorio, f"output\REL_{instancia}--PADRAO_BACKBONE_COM_RK.txt")

# print(SOLUCAO)
# f.mostra_arvore_e_diametro(SOLUCAO['AG'])
# f.mostra_arvore_diametro_e_custo(SOLUCAO['AG'])