'''
No es nada fuera de lo normal, implementa las funciones vistas en clase
'''

def ordenar_insercion_array(lista):
    # Recorremos desde el segundo elemento (índice 1) hasta el final;
    # el elemento en la posición 0 se considera inicialmente ordenado.
    for i in range(1, len(lista)):
        auxi = lista[i]  # Guardamos el objeto actual para insertarlo en su hueco
        j = i - 1        # Índice del último elemento de la sublista ya ordenada

        # Desplazamos hacia la derecha los elementos con `id` mayor que `auxi.id`
        while j >= 0 and lista[j].id > auxi.id:
            lista[j + 1] = lista[j]
            j = j - 1

        # Colocamos `auxi` en la posición libre encontrada
        lista[j + 1] = auxi


def busqueda_secuencial(lista, id):
    for i in range(len(lista)):
        if lista[i].id == id:
            return lista[i]  # Coincidencia encontrada

    return None  # No se encontró ningún elemento con ese `id`


def busqueda_binaria_iter(lista, id):
    inicio = 0
    final = len(lista) - 1

    while inicio <= final:
        # Calculamos el índice central (división entera)
        medio = (inicio + final) // 2

        if lista[medio].id == id:
            return lista[medio]  # Encontrado
        elif lista[medio].id < id:
            # El objetivo está en la mitad derecha
            inicio = medio + 1
        else:
            # El objetivo está en la mitad izquierda
            final = medio - 1

    return None  # El rango se agotó sin encontrar el `id`


def busqueda_binaria_rec(lista, id, inicio=0, final=None):
    # En la primera llamada, `final` no se pasa y se inicializa al último índice
    if final is None:
        final = len(lista) - 1

    # Caso base: no quedan elementos por revisar
    if inicio > final:
        return None

    medio = (inicio + final) // 2

    if lista[medio].id == id:
        return lista[medio]  # Caso base de éxito
    elif lista[medio].id < id:
        # Llamada recursiva sobre la mitad derecha
        return busqueda_binaria_rec(lista, id, medio + 1, final)
    else:
        # Llamada recursiva sobre la mitad izquierda
        return busqueda_binaria_rec(lista, id, inicio, medio - 1)
