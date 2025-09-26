# Importação de subrotinas para auxiliar no código principal
# import crossover as cx
# import mutation as mt

import funcoes as f
import BRKGA_sub_functions as b
import networkx as nx
import time

import DECODER_niveis as decN

display = False
criar_arquivo_png = False



### ===============================================================================================================###
# RECEBE A POPULAÇÃO EM FORMATO DE Chaves, decodifica, avalia e ordena, retornando vetor de achevs ordenadas.
def avalia_populacao(P, D, MATRIZ, display=0):  
    if display: print(f"Avaliando a População - {len(P)} indivíduos")  
    num = len(MATRIZ)    
    somatorio = 0
    Paval = []
    # print("\n>>>> Avaliando População P", len(P), "cromossomos")
    
    for i in P:
        # print("\n", i)
        Iaval = decN.decoder(D, i, MATRIZ, 0)        
        Paval.append(Iaval)
        
        # Verifica se as arestas informadas do grafo formam ciclo e se é uma árvore válida.
        caminho_uv, custo = f.list_uvw_to_uv(Iaval["AG"])
        ciclo, earvore = f.verifica_grafo(caminho_uv, num)   
        
        Iaval["custo"] = round(b.fitness(custo, Iaval["Di"], D, ciclo, earvore),4)
        somatorio+=Iaval["custo"]   
        # print(i['chaves'], i['custo'])     
        
    
    # # Atualizando novamente a aptidão...    
    # # ordenando...
    Paval = sorted(Paval, key=lambda x: x["custo"])
    PopChavesOrdenadas = []
    PopAptOrdenada = []
    melhor_da_geracao = Paval[0]["custo"]
    # custo_backbone = Paval[0]["backbone_custo"]
    custo_backbone = 0
    
    for i in Paval:
        PopChavesOrdenadas.append((i["chaves"]))        
        PopAptOrdenada.append((i["custo"]))        
        # if display: print(i['custo'])   ## print(i['chaves'],
    
    if display: print("População avaliada com sucesso!\n")
    # return PopChavesOrdenadas, Paval, somatorio
    return PopChavesOrdenadas, PopAptOrdenada, melhor_da_geracao, custo_backbone


## ==================================================================================================== ####

def BRKGA(Npop, geracoes, Ne, Nm, Nc, percMut, prob_he, D, MATRIZ, custo_otimo=0, Dm=0):    
    print("***  ------   Algoritmo B.R.K.G.A.   ----- ***") 

    print(f"PARÂMETROS:")
    print(f"Tam. População: {Npop} - Gerações: {geracoes}")
    print(f"Perc. Elites: {Ne}")
    print(f"Perc. Mutantes: {Nm} - Taxa de Mutação de Genes: {percMut}")    
    print(f"Perc. Cruzados: {Nc} - Prob. de herança de um elite: {prob_he}\n")

    melhores_chaves = []
    apt_por_geracao = []
    melhores_por_geracao = []
    backbone_dos_melhores_por_geracao = []

    melhor = 999999999

    M = []
    P = []
    Pe = [] 
    Pm = []
    Pc = [] 
    Pprox = []
    ger = 0 
    otimo = False

    cb = 0 # Custo do Backbone do Indivíduo

    ### ---------------------- INICIO DO BKKGA ---------------------- ###

    # INCIALIZA A POPULAÇÃO...
    P = b.inicializa_populacao(Npop, MATRIZ, 0)

    # AVALIA E ORDENA A POPULAÇÃO...
    ### ATENÇÃO AQUI! ------- *** A FUNÇÃO DE AVALIAÇÃO TAMBÉM ORDENA OS CUSTOS... 
    P, aptg, Mg, cb = avalia_populacao(P, D, MATRIZ, 1)

    melhor = Mg

    print(f"Melhor custo da População Inicial (Ger: {ger}):", melhor)

    # Para construçao do gráfico de resultados... 
    melhores_chaves.append(P[0])    # Conjunto com as chaves do melhor indivíduo da geração inicial.
    apt_por_geracao.append(aptg)    # Conjunto com valores dos Custos dos indivíduos da população inicial em ordem crescente.
    melhores_por_geracao.append(Mg) # Melhor custo da população inicial (Menor custo)
    backbone_dos_melhores_por_geracao.append(cb) # Melhor custo da população inicial (Menor custo)

    # M = decN.decoder(D, P[0], MATRIZ, 0)
    M = melhor
    Gm = 0
    ger_sem_melhora=0

    while ger < geracoes and not otimo:
        ger+=1
        # print("-"*130,"\n ---------- >>>>  GERAÇÃO:", ger," <<<< ", f"{len(P)} indivíduos","-"*100,"\n","-"*130)
        
        # PARTICIONA A POPULAÇÃO EM Pe e P.
        Pe, P = b.particiona_pulacao(P, Ne)       # Elite(Pe) e Não-Elite(P - Pe)

        # COPIA OS INDIVÍDUSO ELITE PARA PROX. GERAÇÃO...
        Pprox = b.elite_prox_geracao(Pe)         
        
        # M U T A Ç Ã O
        # Gere o conjunto de Mutantes Pm
        Pm = b.gerar_mutantes(P , Nm, percMut)	      
        # Pm = gerar_mutantes_melhores(P, Nm, percMut, D, MATRIZ, 20)	  # Gere o conjunto de Mutantes Pm

        # C R U Z A M E N T O
        # Gere o conjunto de filhos a partir de um elite com não elite.
        # Pc = gerar_mutantes_melhores(P, Nm, percMut*3, D, MATRIZ, 20)	  # Gere o conjunto de Mutantes Pm
        # Pc = gerar_mutantes(Pe, Nm, percMut*2)           
        Pc = b.cruzamento(Pe, P, prob_he, 0)

        # ATUALIZA A POPULAÇÃO
        Pprox = []
        Pprox = b.atualiza_populacao(Pe, Pm, Pc, P, Npop)
        
        # Sobrescreve a geração anterior... 
        P = []
        P = Pprox.copy()
        
        # AVALIAÇÃO E ORDENA A POPULAÇÃO...
        P, aptg, Mg, cb = avalia_populacao(P, D, MATRIZ, 0)

        # Recortando os piores indivídudos de acordo com o tamanho da população informado.
        P = P[:Npop]        

        # Registra os melhores dessa geração
        melhores_chaves.append(P[0])
        apt_por_geracao.append(aptg)
        melhores_por_geracao.append(Mg)
        backbone_dos_melhores_por_geracao.append(cb) # Melhor custo da população inicial (Menor custo)

        # Decodificando o melhor ind da geração e verificando se é melhor. Guarda sempre os dados do melhor em "M"
        # Mgk = decN.decoder(D, P[0],MATRIZ, 0)

        # if Mg == Mgk['custo']:
        #     # pass
        #     print(F"Mg ({Mg})==({Mgk['custo']}) Mgk Tá tudo certo! - Docoder tá correto!")
        # else:
        #     print("Ops: Mg e MgK são diferentes")
        
        # ARMAZENANDO O MELHOR INDIVÍDUO
        if  Mg < melhor:
            ger_sem_melhora=0
            M = P[0]
            melhor = Mg
            Gm = ger
            print(f"\rHOUVE MELHORA!Geração: {ger} Custo: {melhor}                                            ", end="", flush=1)
        else:
            ger_sem_melhora+=1
            print(f"\rExecutando Ger. atual: {ger} Melhor: {melhor} em Ger:{Gm} - {ger_sem_melhora} gerações sem melhora", end="")
            if ger_sem_melhora > 20:
                break
        
        # veficando se o valor ótimo foi encontrado
        if custo_otimo == melhor and melhor != 0:
            otimo = True

        # print(f">>>>> ----- MELHOR DE TODOS (M): {M['custo']} na geração {Gm}")
        # print(f">>>>> ----- Melhor Indivíduo da Geração {ger}: {Mg}")
        # print(f">>>>> ----- Melhor Indivíduo Mgk: {Mgk['custo']}")
        # print(f">>>>> ----- Chaves Indivíduo Mgk: {Mgk['chaves']}")
        
        # Incrementando a geração...

    # APÓS O CRITÉRIO DE PARADA APRESENTA OS RESULTADOS E RETORNA O MELHOR INDIVÍDUO

    print("\n","="*120,"\n>>> *** MELHOR INDIVÍDUO FINAL *** <<<:", melhor)
    print("Gerações executadas:", ger, "--> Otimo encontrado?", otimo)
    print(":) - Melhor indviduo Solução:",">>> Custo:", round(melhor,3),"- Diametro:", D, ">>> Geração:", Gm)
    if custo_otimo: print(":D - AGM opmt. p/ referencia:",">>> Custo:", custo_otimo, "- Diametro:", Dm,"<<<","\n","="*120)    

    # f.mostra_arvore_3_camadas(M['AG'], M['backbone_uvw'], M['backbone_nos'], M['nos_block'], 0)
    # f.plotar_grafico_linhas(apt_por_geracao)
    # f.mostrar_graficos_linhas_sobrepostas(backbone_dos_melhores_por_geracao, melhores_por_geracao, display=0)
    # f.plotar_grafico_linhas_simples(melhores_por_geracao, f"D = {D} - Geração: {Gm} - Melhor custo AGCM-RD: {M['custo']}")
    # f.plotar_grafico_linhas_simples(backbone_dos_melhores_por_geracao, f"D = {D} - Geração: {Gm} - Custo do Backbone: {M['backbone_custo']}")
    # f.mostra_arvore_diametro_e_custo(M['AG'], mostrar_pesos=0, show=0, arquivo="Testes")
    
    # arvore, custo = f.list_uvw_to_uv(M["AG"])
    # f.mostra_arvore_diametro_e_custo(melhor['AG'])

    # f.mostrar_grafo(MATRIZ, arvore, D,"", custo, "Melhor",1)
    # print(M)
    return melhor, melhores_chaves[0]


configs = []
# Npop,     gera,     Ne,     Nm,    Nc,   percMut,    prob_He,    MATRIZ,  f"K7_{i}"
# #       def BRKGA(  Npop,  geracoes,   Ne,   Nm,      Nc,   percMut,    prob_he,  D,  MATRIZ, custo_otimo=0, Dm=0):

# configs.append([        10,        10,  0.45,  0.35,   0.2,      0.05,       0.70])
# configs.append([        10,        10,  0.45,  0.35,   0.2,      0.05,       0.70])
# configs.append([        50,        50,  0.40,  0.30,  0.3,      0.30,       0.70])
# configs.append([     75,        75,  0.45,  0.35,     0.3,      0.20,       0.70])
# configs.append([     100,        100,  0.40,  0.25,   0.35,      0.20,       0.70])
configs.append([     1200,        300,  0.41,  0.25,  0.29,   0.29,   0.69])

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


# Nome do seu arquivo
instancias = [
"c_v50_d5_1.txt",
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
# "c_v500_d20_1.txt",
# "c_v500_d20_2.txt",
# "c_v500_d20_3.txt",
# "c_v500_d20_4.txt",
# "c_v500_d20_5.txt",
]



Q = 1
relatorio = []

# # **EXECUÇÃO EM LOTE**
path = 'instancias\euclidianas\\'
solucoes = []
for instancia in instancias:
    print("="*120)
    print("ARQUIVO: ", instancia)
    arquivo = path + instancia
    MATRIZ, lista_uvw, nV, D = f.ler_grafo_de_arquivo_lista_uvw(arquivo)     

    for N in range(Q):
        print("")
        print("="*120)
        print("INSTÂNCIA:", instancia, "EXECUÇÃO:", N+1)
        print("="*120)
        for P in configs:
            
            # print(f"Parâmetros do BRGKA:--->>> Npop={P[0]}, geracoes={P[1]}, Ne={P[2]}, Nm={P[3]}, Nc={P[4]}, percMut={P[5]}, prob_He={P[6]}" )
            tempo_inicial = time.time()
            # SOLUCAO = BRKGA(Npop, geracoes, Ne, Nm, Nc, percMut, prob_He, D, MATRIZ)
            SOLUCAO = BRKGA(P[0], P[1], P[2], P[3], P[4], P[5], P[6], D, MATRIZ, 0)
            print("Soluçao:", SOLUCAO)

            #validando
            print("Decoder Prova:")
            decN.decoder(D, SOLUCAO[1],MATRIZ, 0)


            tempo_final = time.time()
            tempo_execucao = tempo_final - tempo_inicial
            tempo = round(tempo_execucao,3)            
            print("\nTempo de execução:", tempo,"segs.")

            solucoes.append((instancia, SOLUCAO))                      

            # texto_relatorio = f"{instancia}\tExec:{N+1:02}\tCusto: {SOLUCAO[0]:.4f}\tTempo exec: {tempo:.3f}"
            # relatorio.append(texto_relatorio)
            # print(texto_relatorio)

            # f.salvar_dados_em_texto(relatorio, f"output\MAIO_{instancia}_teste_PADRÃO_NIVEIS_SEM_RK.txt")
            # print("INSTANCIA:", instancia, "FINALIZADA\n\n")

