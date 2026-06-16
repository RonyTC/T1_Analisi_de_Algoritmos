#BUSQUEDA LINEAL
def busqueda_lineal(lista, codigo):
    for i in range(len(lista)):
        if lista[i]["codigo"] == codigo:
            return i
    return -1
#BUSQUEDA LINEAL ACOTADA
def busqueda_lineal_acotada(lista, codigo, limite):
    for i in range(min(limite, len(lista))):
        if lista[i]["codigo"] == codigo:
            return i
    return -1
#BUSQUEDA BINARIA ITERATIVA
def binaria_iterativa(lista, codigo):
    inicio = 0
    fin = len(lista)-1

    while inicio <= fin:
        medio = (inicio + fin)//2

        if lista[medio]["codigo"] == codigo:
            return medio

        elif lista[medio]["codigo"] < codigo:
            inicio = medio + 1
        else:
            fin = medio - 1

    return -1
