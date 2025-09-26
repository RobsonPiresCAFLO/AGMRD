def dividir_niveis(N, valores):    
    nivel0 = []  # Lista para armazenar os elementos do nível 0

    # Verifica se N é par ou ímpar
    if N % 2 == 0:  # N é par
        nivel0.append(valores[0])  # Adiciona o primeiro elemento a nivel0
        valores_restantes = valores[1:]  # Remove o primeiro elemento
        num_subconjuntos = min(N // 2, len(valores_restantes))  # Define o número de subconjuntos desejados
    else:  # N é ímpar
        nivel0.extend(valores[:2])  # Adiciona os dois primeiros elementos a nivel0
        valores_restantes = valores[2:]  # Remove os dois primeiros elementos
        num_subconjuntos = min((N - 1) // 2, len(valores_restantes))  # Define o número de subconjuntos desejados

    # Divide os valores restantes em subconjuntos
    subconjuntos = [[] for _ in range(num_subconjuntos)]
    for i, valor in enumerate(valores_restantes):
        subconjuntos[i % num_subconjuntos].append(valor)
    
    nivel0, subconjuntos
    
    niveis = []
    niveis = subconjuntos.copy()
    niveis.insert(0, nivel0)

    return niveis


# DECODIFICADOR POR CAMADA...
def decoder(D, chaves_sorteadas, MATRIZ, display=0):
    SOL = []
    custo = 0
    niveis = dividir_niveis(D, chaves_sorteadas)
    if display: print("Diâmetro:", D)

    if len(niveis[0]) > 1:
        # print(niveis[0])
        # print(niveis[0][0], niveis[0][1], MATRIZ[niveis[0][0], niveis[0][1]])
        SOL.append((niveis[0][0], niveis[0][1], MATRIZ[niveis[0][0], niveis[0][1]]))
        custo+=MATRIZ[niveis[0][0], niveis[0][1]]
       
    # A variável Níveis deverá ter o conjunto de nós separado por nível.
    for N in range(len(niveis)-1):
        if display: 
            print("="*5*len(niveis[N]))
            print(f"N{N}", niveis[N])
            print(f"N{N+1}", niveis[N+1])
        
        # REALIZANDO CONEXÃO ENTRE N[IVEIS
        for j in niveis[N+1]:
            menor = 9999999
            for i in niveis[N]:
                # print(f"Aresta: {i:2}--{j:2}: {MATRIZ[i, j]:4f}")
                if MATRIZ[i, j] < menor:
                    menor = MATRIZ[i, j]
                    u = i
                    v = j
            # print(f"{u}--{v}: {menor}")
            SOL.append((u, v, menor))
            custo+=menor     
    
    dic_indviduo = {
                "Di": D, 
                "custo": custo, 
                "niveis": niveis,
                "chaves": chaves_sorteadas, 
                "AG": SOL
                # "nos_block": niveis[-1],
                # "backbone_custo": SOL[0][2],
                # "backbone_uvw": SOL[0],
                }
    return dic_indviduo