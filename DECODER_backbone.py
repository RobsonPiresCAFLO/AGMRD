
### ===============================================================================================================###
    #### DECODER MODIFICADO PARA D-1
### ===============================================================================================================###

# HEURÍSTICA CONSTRUTIVA
# Definindo Backbone --> Selecionar D+1 Vértices
# Obs: O Backbone já estabelece o diâmetro do grafo, logo não será possível conectar arestas aos vértices das extremidades.
# Definido o Backbone = Não se deve conectar nenhuma aresta aos vértices das extremidades.
def decoder(D, chaves_sorteadas, MATRIX, display=0):
    nV = len(MATRIX)
    backbone = []       # Será um conjunto de arestas no formato (u, v, peso)
    backbone_nos = []  
    backbone_custo = 0 
    individuo = []
    custo = 0
    # custo_backbone = 0
    # custo_diametro = 0
    if D == 0 or nV < 2:
        print(f"Não é possível gerar uma AG com este diâmetro = {D} e o número de vértices < 2")    
    else:
        for i in range(0, D-1):
            j = i+1
            if display: print(chaves_sorteadas[i],end=' ')
            backbone_nos.append(chaves_sorteadas[i])
            if j != D-1 and MATRIX[i][j] != 0:
                backbone_custo+=MATRIX[chaves_sorteadas[i]][chaves_sorteadas[j]]
                backbone.append((chaves_sorteadas[i], chaves_sorteadas[j], MATRIX[chaves_sorteadas[i]][chaves_sorteadas[j]]))
        
        if display: 
            print("\nDiâmetro estabelecido: ", D)
            print(f"Chaves Sorteadas:  {len(chaves_sorteadas)} ->> {chaves_sorteadas}")
            print(f"Nós do  Backbone:  {len(backbone_nos)} ->> {backbone_nos}")
            print(f"Arestas do Backbone: {len(backbone)} ->> {backbone}")

        # DEFININDO CENTRO DO BACKBONE
        if D%2: #ímpar - Escolher uma aresta central do backbone --- pegar a de menor peso???        
            centro = int(len(backbone)/2)+1
            if display: print(f"Centro: {centro}: Aresta: {backbone[centro-1]}" )
            # print(f"Vértices conectáveis: {backbone[centro-2][0]}, {backbone[centro][1]}")    
        else:
            centro = int((len(backbone)+1)/2)
            if display: print(f"Vértice central é: {chaves_sorteadas[centro]}")

        nos_bloqueados = []
        # nos_bloqueados.append(backbone_nos[0])
        # nos_bloqueados.append(backbone_nos[len(backbone_nos)-1])
        # if display: print("Nós bloqueados (extemidades do backbone): ", nos_bloqueados)


        # Conjunto de vértices fora do Backbone
        R = (nV)-(D-1) # Número de vértices restantes...
        if display: print(f"Nós fora do Backbone: {R}")
        nos_restantes = []
        for restantes in range(D-1, nV):
            nos_restantes.append(chaves_sorteadas[restantes])
            # print(restantes, MATRIX[restantes],end=" ")
            if display: print(chaves_sorteadas[restantes],end=" ")

        # print("")
        infinito = 9999999

        individuo = backbone.copy()
        u = 0
        v = 0
        for i in nos_restantes:
            menor = infinito
            for j in backbone_nos:
                if MATRIX[i][j] != 0: # and j not in nos_bloqueados:
                    if MATRIX[i][j] < menor:
                        menor = MATRIX[i][j]
                        u = i
                        v = j
                    if display: print(f"{i},{j}: {MATRIX[i][j]}")
            if display: print(f"Menor: ({u}--{v}): {menor}")
            individuo.append((u, v, menor))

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
    dic_indviduo = {
                    "Di": Di, 
                    "custo": custo, 
                    "backbone_custo": backbone_custo,
                    "backbone_nos": backbone_nos,
                    "backbone_uvw": backbone,
                    "nos_block": nos_bloqueados,
                    "chaves": chaves_sorteadas, 
                    "AG": individuo 
                    }
    return dic_indviduo