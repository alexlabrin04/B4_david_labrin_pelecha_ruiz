def ordenar_insercion_lista(lista):

    for i in range(1, len(lista)):

        auxi = lista[i]
        j = i - 1

        while j >= 0 and lista[j].id > auxi.id:

            lista[j + 1] = lista[j]
            j = j - 1

        lista[j + 1] = auxi

def busqueda_secuencial(lista, id):

    for i in range(len(lista)):

        if lista[i].id == id:

            return lista[i]

    return None

def busqueda_binaria_iterativa(lista, id):

    inicio = 0
    final = len(lista) - 1

    while inicio <= final:

        medio = (inicio + final) // 2

        if lista[medio].id == id:

            return lista[medio]

        elif lista[medio].id < id:

            inicio = medio + 1

        else:

            final = medio - 1

    return None