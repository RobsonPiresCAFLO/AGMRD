
import random

### ======================================================================= ######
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

### ======================================================================= ######

def mutacao(individuo, perc_mutacao):
    mutante = individuo.copy()
    tamanho = len(mutante)
    quant_mutar = round(tamanho*perc_mutacao)
    print("Genes modificados:", quant_mutar)
    for i in range(0, quant_mutar):
        trocar_elemento_aleatorio(mutante)        
    return mutante

### ======================================================================= ######

def mutacao_de_backbone(individuo, perc_mutacao, D, display=0):
    backbone = individuo[:D+1]
    tail = individuo[D+1:]
    tamanho = len(backbone)
    if display: print(f"Backbone: {backbone}\nNós restantes: {tail}")
    quant_mutar = round(tamanho*perc_mutacao)
    if display: print("Genes modificados:", quant_mutar)
    for i in range(0, quant_mutar):
        trocar_elemento_aleatorio(backbone, 1)
        
    return backbone + tail

### ======================================================================= ######

def mutacao_out_backbone(individuo, perc_mutacao, D, display=0):
    backbone = individuo[:D+1]
    tail = individuo[D+1:]
    tamanho = len(tail)
    if display: print(f"Backbone: {backbone}\nNós restantes: {tail}")
    quant_mutar = round(tamanho*perc_mutacao)
    if display: print("Genes modificados:", quant_mutar)
    for i in range(0, quant_mutar):
        trocar_elemento_aleatorio(tail, 1)
        
    return backbone + tail

### ======================================================================= ######


def trocar_elemento_aleatorio(lista, display=0):
    tam = len(lista)
    if display: print(f"Tamanho do vetor: {tam} elementos", end=" ")
    # Verifique se a lista não está vazia
    if not lista:
        return lista
        print("Não é uma lista")

    iguais = True
    while iguais:
        # Escolha aleatoriamente um índice na lista
        indice_aleatorio = random.randint(0, tam-1)
        # Escolha aleatoriamente um novo índice diferente do índice atual
        novo_indice = random.randint(0, tam-1)
        if not indice_aleatorio == novo_indice:
            iguais = False
    
    if display: print(f"Trocou a posição {indice_aleatorio} com {novo_indice}")

    # Troque os elementos nas posições escolhidas
    lista[indice_aleatorio], lista[novo_indice] = lista[novo_indice], lista[indice_aleatorio]
    return lista

### ======================================================================= ######
import BRKGA_sub_functions as b

def mutacao_evolutiva(indv, D, matrix, quant_tentativas, percMut):
    I = b.decoder(D, indv, matrix)
    Xmelhoras = 0
    tentativas = 0   
    melhor = I.copy()
    while quant_tentativas > tentativas:
        perc = percMut
        mutante = mutacao(indv, perc)
        X = b.decoder(D, mutante, matrix)
        if X['custo'] < melhor['custo']:            
            melhor = X
            print(X['custo'])
            Xmelhoras+=1
        # print(mutante)
        tentativas+=1
        melhora = 1 - (melhor['custo']/I['custo'])
    print(f"Tentou {tentativas} vezes e melhorou {Xmelhoras} - De {I['custo']} para {melhor['custo']} - Melhora de {melhora}%")
    return melhor['chaves']

### ======================================================================= ######


def gerar_mutantes(P, Nm, PerGenes):	  # Gere o conjunto de Mutantes Pm
  Qm = round(len(P)*Nm)
  print(f"\nGerando População Mutante:", Qm,"indivíduos")  
  Pm = []
  for i in range(0, Qm):
    Pm.append(mutacao(P[i], PerGenes))              
    
  print(len(Pm), " Mutante gerados.")
  return Pm

### ======================================================================= ######


def gerar_mutantes_melhores(P, Nm, PerGenes, D, matrix, tentativas):	  # Gere o conjunto de Mutantes Pm
  Qm = round(len(P)*Nm)
  print(f"\nGerando População Mutante:", Qm,"indivíduos")  
  Pm = []
  for i in range(0, Qm):
    Pm.append(mutacao_evolutiva(P[i], D, matrix, tentativas, PerGenes))
    # Pm.append(mutacao(P[i], PerGenes))              
    
  print(len(Pm), " Mutante gerados.")
  return Pm

### ======================================================================= ######

def girar_vetor(vetor, passos):
    for _ in range(passos):
        primeiro_elemento = vetor.pop(0)
        vetor.append(primeiro_elemento)
    return vetor

def mutacao_em_giro(vetor, passo, display=0):      
    Id = b.decoder(D, vetor, MATRIZ, 0)
    print("Chave original:", Id['chaves'], " ==> Custo: ", Id['custo'])
    melhor = Id
    for i in range(len(vetor)):
        vetor = girar_vetor(vetor, passo)
        dec = b.decoder(D, vetor, MATRIZ, 0)
        if dec['custo'] < melhor['custo']:
            melhor = dec
            # print(melhor['chaves'], melhor['custo'])
        if display: print(f"----- Giro {i+1} >:", vetor, " --> Custo: ", dec['custo'])
    
    print("Melhor mutação:", melhor['chaves'], " ==> Custo: ", melhor['custo'])
    return melhor