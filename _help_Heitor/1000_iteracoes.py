melhor_custo = float('inf')
melhor_solucao = []
melhor_p = []

for i in range(1000):
    a, b = RGH()

    if (custo_total(a, grafo) < melhor_custo):
        melhor_custo = custo_total(a, grafo)
        melhor_solucao = a
        melhor_p = b

print(f"Custo RGH: {melhor_custo}\n")
c, d = node_swap(melhor_solucao, melhor_p)
print(f"Custo após Node Swap: {custo_total(c, grafo)}\n")
e, f = leaf_reallocation(c, d)
print(f"Custo após Leaf Reallocation: {custo_total(e, grafo)}\n")


melhor_custo = custo_total(e, grafo)
for i in range(10000):
    a, b = node_swap(e, f)

    if (custo_total(a, grafo) < melhor_custo):
        melhor_custo = custo_total(a, grafo)
        melhor_solucao = a
        melhor_p = b

print(melhor_custo)
print(melhor_solucao)
print(melhor_p)

melhor = float('inf')
for i in range(1000):
    

    a, b, c = RGH()

    if (c < melhor):
        melhor = c

print(melhor)



grafo_ordenado = {}
    for x in range(len(grafo)):
        grafo_ordenado[x] = {k: v for k, v in sorted(grafo[x].items(), key=lambda item: item[1])}