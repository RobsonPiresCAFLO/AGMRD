from ler_grafo import trocar_valores, get_all_descendants, remover_arestas, can_reach_node


solucao_inicial = [(1, 57), (57, 16), (57, 43), (43, 44), (16, 6), (43, 45), (57, 33), (43, 22), (33, 56), (22, 35), (45, 49), (44, 61), (45, 21), (44, 24), (45, 11), (44, 8), (45, 10), (44, 29), (43, 38), (45, 30), (57, 13), (33, 63), (56, 34), (1, 5), (1, 39), (56, 67), (16, 58), (57, 18), (16, 46), (46, 60), (6, 65), (58, 53), (13, 9), (56, 47), (13, 48), (56, 12), (44, 17), (43, 0), (33, 20), (1, 27), (46, 37), (20, 26), (45, 7), (9, 23), (48, 59), (63, 31), (16, 15), (15, 68), (44, 51), (45, 69), (44, 66), (9, 55), (56, 19), (15, 4), (58, 25), (48, 64), (48, 36), (33, 52), (0, 62), (6, 32), (6, 50), (56, 42), (16, 14), (58, 3), (14, 28), (33, 40), (6, 41), (44, 54), (1, 2)]
p = [2, 0, 1, 3, 3, 1, 2, 3, 3, 2, 3, 3, 3, 1, 2, 2, 1, 3, 1, 3, 2, 3, 2, 3, 3, 3, 3, 1, 3, 3, 3, 3, 3, 1, 3, 3, 3, 3, 2, 1, 2, 3, 3, 1, 2, 2, 2, 3, 2, 3, 3, 3, 2, 3, 3, 3, 2, 0, 2, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3, 3]

'''
#print(can_reach_node(solucao, 0, 3))
def opt_1(solucao_inicial, p):
    ultimo_nivel = math.floor(valor_diametro/2)

no = 16
adjacency_list = create_adjacency_list(solucao_inicial)
descendants = get_all_descendants(adjacency_list, no)
p_max = -1
for x in range(len(descendants)):
    filho = descendants[x]
    if (p[filho] > p_max):
        p_max = p[filho]

print(p_max)
'''


# Exemplo de uso
arestas = [(0, 1), (1, 2), (2, 1), (2, 3), (3, 2)]
print(trocar_valores(arestas, 1, 3))