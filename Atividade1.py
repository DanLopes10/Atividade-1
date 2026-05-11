grafo = {}
grafo["poster"] = {"disco": 5, "cartaz": 0}
grafo["disco"] = {"lp": 15, "baixo": 20}
grafo["cartaz"] = {"lp": 30, "baixo": 35}
grafo["lp"] = {"piano": 20}
grafo["baixo"] = {"piano": 10}
grafo["piano"] = {}

custos = {"disco": 5, "cartaz": 0, "lp": float("inf"), "baixo": float("inf"), "piano": float("inf")}
pais = {"disco": "poster", "cartaz": "poster", "lp": None, "baixo": None, "piano": None}

processados = []

def ache_no_custo_mais_baixo(custos):
    custo_mais_baixo = float("inf")
    no_custo_mais_baixo = None
    for no in custos:
        custo = custos[no]
        if custo < custo_mais_baixo and no not in processados:
            custo_mais_baixo = custo
            no_custo_mais_baixo = no
    return no_custo_mais_baixo

no = ache_no_custo_mais_baixo(custos)

while no is not None:
    custo = custos[no]
    vizinhos = grafo[no]
    for v in vizinhos.keys():
        novo_custo = custo + vizinhos[v]
        if custos[v] > novo_custo:
            custos[v] = novo_custo
            pais[v] = no
    processados.append(no)
    no = ache_no_custo_mais_baixo(custos)

print(custos["piano"])