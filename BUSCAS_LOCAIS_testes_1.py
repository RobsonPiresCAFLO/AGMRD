import funcoes as f
import plotar_grafos_niveis as gn
import BRKGA_sub_functions as b
import networkx as nx
import time
from datetime import datetime
import a_CARREGAR_LOTE_SOLUCOES_INICIAIS_PARA_ILS as SOLBL
import sys

configs = []


path = 'instancias\euclidianas\\'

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

## Para cada instância resolvida pelo BRKGA foram geradas 5 soluções iniciais (Com resultados próximos, mas diferentes)
# execucoes = [1, 2, 3, 4,]
execucoes = [1, 2, 3, 4, 5]
# execucoes = [3]

# BULCA LOCAL - PERCORRENDO NÍVEIS... Começando de baixo para cima sem incluir o nível 0
def busca_local_por_niveis(MATRIZ, solucao_inicial, niveis, display=0):
    solini = solucao_inicial.copy()
    nova_lista_niveis = niveis.copy()
    tempo_inicial = time.time()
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
                                print(f"OK Aceita troca: Niv:{ordem_nivel} pos:{pos:2} \tda {aresta_velha} \tpor {nova_aresta}")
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

    print("Mudanças realizadas:", mudancas_feitas)
    if display: print(f"Nº de arestas: {len(solini)} - É uma árvore válida? {f.is_valid_tree(solini)}")
    custo, Diam = f.calcular_diametro(solini)
    print("Custo:", custo, "Diametro:", Diam)
    tempo_final = time.time()
    tempo_execucao = tempo_final - tempo_inicial
    tempo = round(tempo_execucao,3)
    if display: print("Tempo de execução:", tempo,"segs.")
    # return custo, Diam, solini, nova_lista_niveis, tempo_execucao
    return {'custo': custo, 'Di': Diam, 'lista_uvw': solini, 'niveis': nova_lista_niveis, 'tempo': tempo_execucao}

resultados = []
relatorio = ""
for instancia in instancias:
    
    # instancia = instancias[0]
    arquivo = path + instancia
    grafo_nx, lista_uvw_completo, nV, D = f.ler_grafo_de_arquivo_lista_uvw(arquivo)
    MATRIZ = f.converte_lista_em_matriz(grafo_nx)


    for exec in execucoes:
        print("="*120)
        print(f"Instância: {instancia} - AGRD Base: {exec}")
        print("="*120)
        SOL = SOLBL.carrega_dados_instancia(instancia, exec)
        A = SOL['AGRD'].copy()
        N = SOL['NIVEIS'].copy()
        # Executando novamente. tendo como entrada o resultado melhorado.
        R2 = busca_local_por_niveis(MATRIZ, A, N, 0)
        tentativas = 5
        melhora = R2['custo']
        while tentativas >= 0:            
            print(f"\nTentativa {tentativas}")
            R2 = busca_local_por_niveis(MATRIZ, R2['lista_uvw'], R2['niveis'], 0)
            # print(R2)    
            tentativas-=1
            if R2['custo'] < melhora:
                melhora = R2['custo']
        resultados.append((instancia, SOL['CUSTO'], melhora, R2['tempo']))
        texto_relatorio = f"{instancia}\tCusto: {SOL['CUSTO']:.4f}\tCusto após ILS: {melhora:.4f}\tTempo exec: {R2['tempo']:.3f}\n"
        relatorio = relatorio + texto_relatorio


# f.salvar_dados_em_texto(relatorio, f"output\RELATORIO_BUSCA_LOCAL_1.txt")
for res in resultados:    
    print(res)