import funcoes as f
import crossover as cx
import networkx as nx
import time
import DECODER_niveis

### ===============================================================================================================###
# GERAR A POPULAÇÃO INCIAL PARA O BRKGA  ou outro Algoritmo Genético
# criar vetor de chave aleatória - Passar o vetor de vértices ou matriz de pesos como parâmetro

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
        chaves_sorteadas.append(chave)
    return chaves_sorteadas

### ===============================================================================================================###
def gerar_individuo(MATRIZ):
    indv = random_keys(MATRIZ)
    return indv
### ===============================================================================================================###

def inicializa_populacao(Npop, MATRIZ, display=0):
    if display: print(f">>> INCIALIZANDO POPULAÇÃO = {Npop} indivíduos")
    P = []
    for i in range(0, Npop):
        indv = gerar_individuo(MATRIZ)
        if display: print(indv)        
        P.append(indv)
    if display: print("População incializada com sucesso -",Npop, "indivíduos gerados")
    return P

### ===============================================================================================================###

def fitness(custo, Di, D, ciclo, earvore):
    aval = 0
    if ciclo:
        custo+=10000
    if not earvore:
        custo+=10000
    if custo != 0:        
        aval+=custo
        if D != Di:  #penalização por estar fora do diametro
            aval+=1000
    else:
        aval = 10000
    return aval



### ===============================================================================================================###

def particiona_pulacao(P, Ne, display=0):     # Elite(Pe) e Não-Elite(P - Pe)
    # Selecionar Pe (População Elite  entre 10% e 25% da População P)
    Pe = []
    PeN = round(len(P)*Ne)
    if display: 
        print("\nParticionando População...")
        print(f"Pegar os {PeN} melhores indivíduos para o Conjunto Pe (Pop. Elite)")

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
    
    
    if display:  print(f"População atual particionada!\n{len(Pe)} Elites\n{len(P)} Pop Geral")
    return Pe, P

### ===============================================================================================================###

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


### ===============================================================================================================###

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

### ===============================================================================================================###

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

### ===============================================================================================================###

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


### ===============================================================================================================###

def gerar_mutantes(P, Nm, PerGenes, display=0):	  # Gere o conjunto de Mutantes Pm
  Qm = round(len(P)*Nm)
  if display: print(f"\nGerando População Mutante:", Qm,"indivíduos")  
  Pm = []
  for i in range(0, Qm):
    Pm.append(mutacao(P[i], PerGenes))              
    
  if display: print(len(Pm), " Mutante gerados.")
  return Pm

### ===============================================================================================================###

# faz o cruzamento de um Elite com Não Elite... 
def cruzamento(Pe, P, prob_He, display=0):
    if display: print("Iniciando cruzamento de Pe com P")
    Pc = []
    for i in range(0, round(len(Pe))):	  # Para i = 1 até (P-Pe-Pm) faça    
        if display: print("Individuo", i, "de Pe")
        # f1, f2 = cx.PUC(Pe[i], P[i], prob_He)    # Realize o Cruzamento Uniforme Parametrizado        
        prob_He+=1
        f1, f2 = cx.cx_crossover(Pe[i], P[i])             # CX é mais constante dos resultados
        # f1, f2 = cx.pmx_crossover(Pe[i], P[i])            # PMX gera muitas penalizações por anomalia... vetores de saída normais.
        # f1, f2 = cx.ox_crossover(Pe[i], P[i])             # OX gera vetores incompletos, causando erros...
        # f1, f2 = cx.ox2_crossover(Pe[i], P[i])            # OX2 também gera vetores incompletos, causando erros...
        # f1, f2 = cx.pos_crossover(Pe[i], P[i])            # POS gera mais penalizações do que melhoria... vetores de saida normais.
        # f1, f2 = cx.eax_crossover(Pe[i], P[i], MATRIX)    # EAX é muito lento na execução... não apresentou resultados.        
        Pc.append(f1)
        Pc.append(f2)
    if display: print(f"{len(Pc)} filhos gerados!")
    return Pc

### ===============================================================================================================###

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
    

### ===============================================================================================================###
# Copie os Indivíduos do Conjunto Elite para a Próxima Geracao
def elite_prox_geracao(Pe, display=0):      
    if display: print("\nCopiando Pe para próxima geração")
    PproxG = Pe.copy()
    if display: print(len(PproxG),"indivíduos Pe (Elite) copiados para a Próxima Geração\n")
    return PproxG    

### ===============================================================================================================###

def custo_backbone(vetor, diametro, MATRIZ, display=0):
    custo_backbone = 0
    # print(f"Diâmetro: {diametro}")
    for i in range(diametro):
        u = vetor[i]
        v = vetor[i+1]
        peso = MATRIZ[u][v]
        if display: print(f"Backbone pos: {i} - Aresta: ({vetor[i]}, {vetor[i+1]}), Peso: {peso}")
        custo_backbone+=peso
    # print(f"Custo do Backbone = {custo_backbone}")
    return custo_backbone

### ===============================================================================================================###
def girar_vetor(vetor, passos):
    for _ in range(passos):
        primeiro_elemento = vetor.pop(0)
        vetor.append(primeiro_elemento)
    return vetor

### ===============================================================================================================###
### ===============================================================================================================###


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
        
        # CORAÇÃO DO B.R.K.G.A. - DECODIFICADOR
        # decoder(D, i, MATRIZ, 0)
        Iaval = DECODER_niveis.decoder(D, i, MATRIZ, 0)
        Paval.append(Iaval)
        
        # Verifica se as arestas informadas do grafo formam ciclo e se é uma árvore válida.
        caminho_uv, custo = f.list_uvw_to_uv(Iaval["AG"])
        ciclo, earvore = f.verifica_grafo(caminho_uv, num)   
        
        Iaval["custo"] = round(fitness(custo, Iaval["Di"], D, ciclo, earvore),3)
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
    
    # if display: print("População avaliada com sucesso!\n")
    # return PopChavesOrdenadas, Paval, somatorio
    return PopChavesOrdenadas, PopAptOrdenada, melhor_da_geracao










### ===============================================================================================================###
# #             ####################### B R K G A ################
### ===============================================================================================================###

def BRKGA(Npop, geracoes, Ne, Nm, Nc, percMut, prob_he, D, MATRIZ, custo_otimo=0, Dm=0):
    tempo_inicial = time.time()
    f.mostrar_data_hora()
    # print("***  ------   ---------------------------------   ----- ***")
    print("Algoritmo - BRKGA   ----- Dec. Níveis ----> v. Default with random_keys in crossover")
    print(f"Pop: {Npop}, Ger: {geracoes} - Ne={Ne} Nm={Nm}({percMut}) Nc={Nc}({prob_he}) ")
    # print("***  ------   ---------------------------------   ----- ***")


    # print(f"PARÂMETROS:")
    # print(f"Tam. População: {Npop} - Gerações: {geracoes}")
    # print(f"Perc. Elites: {Ne}")
    # print(f"Perc. Mutantes: {Nm} - Taxa de Mutação de Genes: {percMut}")    
    # print(f"Perc. Cruzados: {Nc} - Prob. de herança de um elite: {prob_he}\n")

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

    # print(f"Melhor custo da População Inicial (Ger: {ger}):", melhor)

    # Para construçao do gráfico de resultados... 
    melhores_chaves.append(P[0])    # Conjunto com as chaves do melhor indivíduo da geração inicial.
    apt_por_geracao.append(aptg)    # Conjunto com valores dos Custos dos indivíduos da população inicial em ordem crescente.
    melhores_por_geracao.append(Mg) # Melhor custo da população inicial (Menor custo)

    # M = decoder(D, P[0], MATRIZ, 0)
    # M = DECODER_niveis.decoder(D, P[0], MATRIZ, 0)
    M = P[0].copy()
    Gm = 0

    while ger < geracoes and not otimo:   
        print(".", end="", flush=1)  
        ger+=1
        # print(f"Geração: {ger}")
        # print("-"*130,"\n ---------- >>>>  GERAÇÃO:", ger," <<<< ", f"{len(P)} indivíduos","-"*100,"\n","-"*130)
        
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
        # Mgk = decoder(D, P[0],MATRIZ, 0)
        # Mgk = DECODER_niveis.decoder(D, P[0],MATRIZ, 0)
        Mgk = P[0].copy()

        # if Mg == Mgk['custo']:
        #     print(F"Mg ({Mg})==({Mgk['custo']}) Mgk Tá tudo certo! - Docoder tá correto!")
        # else:
        #     print("Ops: Mg e MgK são diferentes")
        
        # ARMAZENANDO O MELHOR INDIVÍDUO
        if  Mg < melhor:
            melhor = Mg
            M = Mgk
            Gm = ger
            # print(f"Geração: {ger} --> Custo: {melhor}")          
        
            
        
        # veficando se o valor ótimo foi encontrado
        if custo_otimo == melhor and melhor != 0:
            otimo = True

        # print(f">>>>> ----- MELHOR DE TODOS (M): {M['custo']} na geração {Gm}")
        # print(f">>>>> ----- Melhor Indivíduo da Geração {ger}: {Mg}")
        # print(f">>>>> ----- Melhor Indivíduo Mgk: {Mgk['custo']}")
        # print(f">>>>> ----- Chaves Indivíduo Mgk: {Mgk['chaves']}")
        
        # Incrementando a geração...
        
    M = DECODER_niveis.decoder(D, M,MATRIZ, 0)

    # APÓS O CRITÉRIO DE PARADA APRESENTA OS RESULTADOS E RETORNA O MELHOR INDIVÍDUO
    # print()
    # print("="*120,"\n>>> ***  BRKGA - MELHOR INDIVÍDUO FINAL *** <<<:", melhor)
    print()
    print("Gerações executadas:", ger, "--> Otimo encontrado?", otimo)
    print("Melhor indviduo Solução:",">>> Custo:", round(M['custo'],3),"- Diametro:", M['Di'], ">>> Geração:", Gm)
    if custo_otimo: print(":D - AGM opmt. p/ referencia:",">>> Custo:", custo_otimo, "- Diametro:", Dm,"<<<","\n","="*120)

    # print( "Chaves:", M['chaves'])
    # print( "Niveis:", M['niveis'])
    # print( "AGRD:", M['AG'])

    tempo_final = time.time()
    tempo_execucao = tempo_final - tempo_inicial
    tempo = round(tempo_execucao,3)
    print("Tempo de execução:", tempo,"segs.")
    # f.mostrar_data_hora()

    # f.plotar_grafico_linhas(apt_por_geracao)
    # f.plotar_grafico_linhas_simples(melhores_por_geracao, f"D = {D} - Geração: {Gm} - Melhor custo AGCM-RD: {M['custo']}")
    # f.mostra_arvore_diametro_e_custo(M['AG'], False)
    # f.mostrar_grafo_uvw(M['AG'])

    # arvore, custo = f.list_uvw_to_uv(M["AG"])
    # f.mostra_arvore_diametro_e_custo(melhor['AG'])

    # f.mostrar_grafo(MATRIZ, arvore, D,"", custo, "Melhor",1)
    # print("Aptidão por geração")
    # print(apt_por_geracao)
    # print("Melhores indivíduos por geração")
    # print(melhores_por_geracao)

    # print(M)
    return M, tempo