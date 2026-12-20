def ordenar_insercion_lista(v):

    for i in range(1, len(v)):

        auxi = v[i]
        j = i - 1

        while j >= 0 and v[j].id > auxi.id:

            v[j + 1] = v[j]
            j = j - 1

        v[j + 1] = auxi