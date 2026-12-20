def ordenar_insercion_lista(v, clave):

    for i in range(1, len(v)):

        auxi = v[i]
        j = i - 1

        while j >= 0 and clave(v[j]) > clave(auxi):

            v[j + 1] = v[j]
            j = j - 1

        v[j + 1] = auxi