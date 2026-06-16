def buscar_cliente(texto):
    resultados = []

    for pedido in pedidos:
        if texto.lower() in pedido["cliente"].lower():
            resultados.append(pedido)

    return resultados

print(buscar_cliente("Maria"))