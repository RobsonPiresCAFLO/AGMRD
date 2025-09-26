import BRKGA_sub_functions as b
# carregar instâncias
instancia = "c_v70_d7_1.txt"
path = 'instancias\euclidianas\\'
arquivo = path + instancia

grafo_nx, lista_uvw, nV, D = b.f.ler_grafo_de_arquivo_lista_uvw(arquivo)
MATRIZ = b.f.converte_lista_em_matriz(grafo_nx)

print(f"Instância: {arquivo}")

# QUANTIDADE DE EXECUÇÕES POR INSTÂNCIA
Q = 2

for exe in range(Q):
       print(f"Execução: {exe+1} de {Q}")
       # EXECURANDO B.R.K.G.A.
       # Set de Parâmetros
       p = [250, 250, 0.40, 0.275, 0.25, 0.20, 0.65, D, MATRIZ, 7.60]
              # BRKGA(Npop, geracoes, Ne, Nm, Nc, percMut, prob_he, D, MATRIZ, custo_otimo=0, Dm=0)
       SOL, t_exec =  b.BRKGA(p[0], p[1], p[2], p[3], p[4], p[5], p[6], D, MATRIZ, custo_otimo=0, Dm=0)

       for nivel in SOL['niveis']:
              print(nivel)

       # EXECUTANDO BUSCAS LOCAIS
