from buscas_locais import aaa, bbb
import networkx as nx

def salvar_texto_em_graphml(texto, caminho_arquivo):
    """
    Salva um texto em um arquivo .graphml.

    Parâmetros:
        texto (str): O texto a ser salvo.
        caminho_arquivo (str): O caminho completo do arquivo .graphml.
    """
    with open(caminho_arquivo, "w") as arquivo:
        arquivo.write(texto)
    print(f"Texto salvo em {caminho_arquivo}.")

def exportar_xml_GraphOnline(niveis, lista_uvw, mostrar_pesos=1, mostrar_arestas=1, largura=1900, altura=1000, espacamento=30):
    # Área de plotagem do grafo
    largura = 1900
    altura = 1000
    espacamento = 30
    # Calculando altura entre os níveis (Altura dos degraus)
    dist_niveis = int(altura/len(niveis))
    # print(dist_niveis)
    # gerando vetor de coordenadas e conjunto de vértives na mesma ordem da solução
    cv = []
    coordenadas = []
    for k, nivel in enumerate(niveis):
        distX = largura/(len(nivel)+1)
        for x, no in enumerate(nivel):
            coordenadas.append(((x+1)*distX, k*dist_niveis + espacamento))
            cv.append(no)

    # print(len(coordenadas), coordenadas)
    # print(len(cv), cv)
    nodes = ""
    # gerando vetor de nós
    for k, i in enumerate(cv):
        node = f'<node positionX="{coordenadas[k][0]}" positionY="{coordenadas[k][1]}" id="{i}" mainText="{i}" upText="" size="35" ></node>'
        nodes+=(node)
    # gerando arestas...
    edges = ""
    if mostrar_arestas:
        # Percorre a árvore e monta a lista em formato XML a lista de arestas
        for k, A in enumerate(lista_uvw):
            if mostrar_pesos:
                peso = A[2]
                mostrarJS = 'true'
            else:
                peso = ""
                mostrarJS = 'false'
            edge = f'<edge source="{A[0]}" target="{A[1]}" isDirect="false" weight="{peso}" useWeight="{mostrarJS}" id="{k+1000}" text="" upText="" arrayStyleStart="" arrayStyleFinish="" model_width="1" model_type="0" model_curveValue="0.1" model_default="true" ></edge>'
            edges+=(edge)
    
    # Referência
    # converter lista para formato xml do GraphOnline
    # Exemplo de nó...
    # node = '<node positionX="140" positionY="82" id="0" mainText="6" upText="" size="35" ></node>'
    # edge = '<edge source="15" target="49" isDirect="false" weight="0.0555236" useWeight="true" id="10048" text="" upText="" arrayStyleStart="" arrayStyleFinish="" model_width="1" model_type="0" model_curveValue="0.1" model_default="true" ></edge>'


    # Montando documento XML final com nós e arestas do grafo
    header = '<?xml version="1.0" encoding="UTF-8"?><graphml><graph id="Graph" uidGraph="50" uidEdge="10049">'
    body = nodes + edges
    footer = '</graph></graphml>'

    document = header + body + footer
    print(document)

    # Salvar em arquivo com extensão: .graphml e importar no graph online.
    #salvar_dados_em_texto(document, f"{arquivo}.graphml")
    salvar_texto_em_graphml(document, "exemplo.graphml")

exportar_xml_GraphOnline(bbb, aaa)