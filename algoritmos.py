def ordenar_insercion_lista(lista):

    for i in range(1, len(lista)):

        auxi = lista[i]
        j = i - 1

        while j >= 0 and lista[j].id > auxi.id:

            lista[j + 1] = lista[j]
            j = j - 1

        lista[j + 1] = auxi