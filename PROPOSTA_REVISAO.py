import a_CARREGAR_LOTE_SOLUCOES_INICIAIS_PARA_ILS as Bout
import funcoes as f
import plotar_grafos_niveis as gn
import buscas_locais as ils
import time as t
# import robson as ils2


path = "instancias\\euclidianas\\"
repeticoes = 1

for instancia in Bout.instancias:    
    print('='*120)
    print(instancia)
    print('='*120)
    RESULTADOS_INSTANCIA = []

    custo_otimo = instancia[4]    
    
    MATRIZ, lista_uvw_completo, nV, D = f.ler_grafo_de_arquivo_lista_uvw(path + instancia[0])   

