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
"c_v50_d5_2.txt",
"c_v50_d5_3.txt",
"c_v50_d5_4.txt",
"c_v50_d5_5.txt",
"c_v70_d7_1.txt",
"c_v70_d7_2.txt",
"c_v70_d7_3.txt",
"c_v70_d7_4.txt",
"c_v70_d7_5.txt",
"c_v100_d10_1.txt",
"c_v100_d10_2.txt",
"c_v100_d10_3.txt",
"c_v100_d10_4.txt",
"c_v100_d10_5.txt",
"c_v250_d15_1.txt",
"c_v250_d15_2.txt",
"c_v250_d15_3.txt",
"c_v250_d15_4.txt",
"c_v250_d15_5.txt",
"c_v500_d20_1.txt",
"c_v500_d20_2.txt",
"c_v500_d20_3.txt",
"c_v500_d20_4.txt",
"c_v500_d20_5.txt",
]

resultados = []
relatorio = ""
for instancia in instancias:
    
    # instancia = instancias[0]
    arquivo = path + instancia
    grafo_nx, lista_uvw_completo, nV, D = f.ler_grafo_de_arquivo_lista_uvw(arquivo)
    MATRIZ = f.converte_lista_em_matriz(grafo_nx)


    for n in range(1,4):
        # print("="*120)
        print(f"Instância: {instancia} - OTT Exec: {n}")
        # print("="*120)
        # def OTT(grafo, D_limite, display=0, show=0):  return CTotal, D, valido, AS
        
        tempo_inicial = time.time()
        SOL = f.OTT(MATRIZ, D, 0, 0)
        tempo_final = time.time()
        tempo_execucao = tempo_final - tempo_inicial
        tempo = round(tempo_execucao,3)
        resultados.append((instancia, SOL[0], tempo))
        texto_relatorio = f"{instancia}\tCusto: {SOL[0]:.3f}\tTempo: {tempo:.3f}\n"
        relatorio = relatorio + texto_relatorio
    f.salvar_dados_em_texto(relatorio, f"output\OTT_lote{instancia}.txt")


for res in resultados:    
    print(res)