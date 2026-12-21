'''
Esto lo único que hace es buscar los módulos 
en el directorio actual, para que pueda importar la clase cancion y algoritmos
'''

import sys
sys.path.insert(0, ".")

from cancion import Cancion
from algoritmos import ordenar_insercion_array
from algoritmos import busqueda_secuencial
from algoritmos import busqueda_binaria_iter
from algoritmos import busqueda_binaria_rec



def crear_catalogo():

def crear_catalogo():
    # Construye una lista de prueba desordenada por id para las pruebas
    catalogo = []
    catalogo.append(Cancion("C007", "Entre dos tierras", "Héroes del silencio", 368))
    catalogo.append(Cancion("C002", "Otra noche", "Kaotiko", 190))
    catalogo.append(Cancion("C005", "Héroe de leyenda", "Héroes del silencio", 248))
    catalogo.append(Cancion("C001", "Bohemian Rhapsody", "Queen", 354))
    catalogo.append(Cancion("C004", "Under pressure", "Queen", 214))
    return catalogo


def sacar_ids(lista):
    # Extrae la secuencia de ids para comparar el orden resultante
    ids = []
    for cancion in lista:
        ids.append(cancion.id)
    return ids


def comprobar(nombre, condicion):
    # Imprime el resultado legible de cada aserción de prueba
    if condicion:
        print("CORRECTO", nombre)
    else:
        print("FALLO", nombre)


def test_ordenar_normal():
    # Caso base: catálogo desordenado
    lista = crear_catalogo()
    ordenar_insercion_array(lista)
    comprobar("Ordena por id", sacar_ids(lista) == ["C001", "C002", "C004", "C005", "C007"])


def test_ordenar_vacia():
    # Caso borde: lista vacía
    lista = []
    ordenar_insercion_array(lista)
    comprobar("Ordenar lista vacia", len(lista) == 0)


def test_ordenar_ya_ordenada():
    # Comprueba idempotencia al reordenar una lista ya ordenada
    lista = crear_catalogo()
    ordenar_insercion_array(lista)
    ordenar_insercion_array(lista)
    comprobar("Ordenar lista ya ordenada", sacar_ids(lista) == ["C001", "C002", "C004", "C005", "C007"])


def test_ordenar_inversa():
    # Peor caso de ordenación: lista en orden inverso
    lista = crear_catalogo()
    ordenar_insercion_array(lista)
    lista.reverse()
    ordenar_insercion_array(lista)
    comprobar("Ordenar lista inversa", sacar_ids(lista) == ["C001", "C002", "C004", "C005", "C007"])


def test_ordenar_estable():
    # Dos canciones con el mismo id: deben conservar su orden original
    lista = []
    lista.append(Cancion("C002", "Segunda", "X", 10))
    lista.append(Cancion("C001", "Primera A", "X", 10))
    lista.append(Cancion("C001", "Primera B", "X", 10))

    ordenar_insercion_array(lista)
    comprobar("Ordenacion estable", lista[0].titulo == "Primera A" and lista[1].titulo == "Primera B")


def test_busqueda_existentes():
    # Verifica los tres algoritmos con todos los ids presentes (requiere lista ordenada)
    lista = crear_catalogo()
    ordenar_insercion_array(lista)
    ids = ["C001", "C002", "C004", "C005", "C007"]

    for id in ids:
        comprobar("Secuencial encuentra " + id, busqueda_secuencial(lista, id).id == id)
        comprobar("Binaria iterativa encuentra " + id, busqueda_binaria_iter(lista, id).id == id)
        comprobar("Binaria recursiva encuentra " + id, busqueda_binaria_rec(lista, id).id == id)


def test_busqueda_inexistentes():
    # Verifica que devuelvan None ante ids ausentes
    lista = crear_catalogo()
    ordenar_insercion_array(lista)
    ids = ["C000", "C003", "C099"]

    for id in ids:
        comprobar("Secuencial no encuentra " + id, busqueda_secuencial(lista, id) is None)
        comprobar("Binaria iterativa no encuentra " + id, busqueda_binaria_iter(lista, id) is None)
        comprobar("Binaria recursiva no encuentra " + id, busqueda_binaria_rec(lista, id) is None)


def test_busqueda_vacia():
    # Comportamiento en listas vacías
    comprobar("Secuencial en lista vacia", busqueda_secuencial([], "C001") is None)
    comprobar("Binaria iterativa en lista vacia", busqueda_binaria_iter([], "C001") is None)
    comprobar("Binaria recursiva en lista vacia", busqueda_binaria_rec([], "C001") is None)


def test_busqueda_un_elemento():
    # Caso límite de tamaño 1 (presente y ausente)
    lista = [Cancion("C001", "A", "X", 10)]

    comprobar("Iterativa con un elemento (existe)", busqueda_binaria_iter(lista, "C001").id == "C001")
    comprobar("Recursiva con un elemento (existe)", busqueda_binaria_rec(lista, "C001").id == "C001")
    comprobar("Iterativa con un elemento (no existe)", busqueda_binaria_iter(lista, "C002") is None)
    comprobar("Recursiva con un elemento (no existe)", busqueda_binaria_rec(lista, "C002") is None)


def test_busqueda_extremos():
    # Comprueba primer y último elemento en búsquedas binarias
    lista = crear_catalogo()
    ordenar_insercion_array(lista)

    comprobar("Iterativa encuentra el primero", busqueda_binaria_iter(lista, "C001").id == "C001")
    comprobar("Iterativa encuentra el ultimo", busqueda_binaria_iter(lista, "C007").id == "C007")
    comprobar("Recursiva encuentra el primero", busqueda_binaria_rec(lista, "C001").id == "C001")
    comprobar("Recursiva encuentra el ultimo", busqueda_binaria_rec(lista, "C007").id == "C007")


# Ejecución de la batería de pruebas de ordenación
print("PRUEBAS DE ORDEN")
print(" ")
test_ordenar_normal()
test_ordenar_vacia()
test_ordenar_ya_ordenada()
test_ordenar_inversa()
test_ordenar_estable()
print(" ")

# Ejecución de la batería de pruebas de búsqueda
print("PRUEBAS DE BUSQUEDA")
print(" ")
test_busqueda_existentes()
test_busqueda_inexistentes()
test_busqueda_vacia()
test_busqueda_un_elemento()
test_busqueda_extremos()
