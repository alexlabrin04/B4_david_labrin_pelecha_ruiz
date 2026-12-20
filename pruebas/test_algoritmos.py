'''
Esto lo único que hace es buscar los módulos 
en el directorio actual, para que pueda importar la clase cancion y algoritmos
'''

import sys
sys.path.insert(0, '.')

from cancion import Cancion
from algoritmos import ordenar_insercion_lista
from algoritmos import busqueda_secuencial
from algoritmos import busqueda_binaria_iterativa
from algoritmos import busqueda_binaria_recursiva

def crear_catalogo():

    catalogo = []

    catalogo.append(Cancion("C007", "Entre dos tierras", "Héroes del silencio", 368))
    catalogo.append(Cancion("C002", "Otra noche", "Kaotiko", 190))
    catalogo.append(Cancion("C005", "Héroe de leyenda", "Héroes del silencio", 248))
    catalogo.append(Cancion("C001", "Bohemian Rhapsody", "Queen", 354))
    catalogo.append(Cancion("C004", "Under pressure", "Queen", 214))

    return catalogo

def sacar_ids(lista):

    ids = []

    for cancion in lista:

        ids.append(cancion.id)

    return ids

def comprobar(nombre, condicion):

    if condicion:

        print("CORRECTO", nombre)

    else:

        print("FALLO", nombre)

def test_ordenar_normal():

    lista = crear_catalogo()
    ordenar_insercion_lista(lista)

    comprobar("Ordena por id", sacar_ids(lista) == ["C001", "C002", "C004", "C005", "C007"])


def test_ordenar_vacia():

    lista = []
    ordenar_insercion_lista(lista)

    comprobar("Ordenar lista vacia", len(lista) == 0)

def test_ordenar_ya_ordenada():

    lista = crear_catalogo()
    ordenar_insercion_lista(lista)
    ordenar_insercion_lista(lista)

    comprobar("Ordenar lista ya ordenada", sacar_ids(lista) == ["C001", "C002", "C004", "C005", "C007"])


def test_ordenar_inversa():

    lista = crear_catalogo()
    ordenar_insercion_lista(lista)
    lista.reverse()
    ordenar_insercion_lista(lista)

    comprobar("Ordenar lista inversa", sacar_ids(lista) == ["C001", "C002", "C004", "C005", "C007"])


def test_ordenar_estable():

    # Dos canciones con el mismo id: deben conservar su orden original
    lista = []

    lista.append(Cancion("C002", "Segunda", "X", 10))
    lista.append(Cancion("C001", "Primera A", "X", 10))
    lista.append(Cancion("C001", "Primera B", "X", 10))

    ordenar_insercion_lista(lista)

    comprobar("Ordenacion estable", lista[0].titulo == "Primera A" and lista[1].titulo == "Primera B")

def test_busqueda_existentes():

    lista = crear_catalogo()
    ordenar_insercion_lista(lista)

    ids = ["C001", "C002", "C004", "C005", "C007"]

    for id in ids:

        comprobar("Secuencial encuentra " + id, busqueda_secuencial(lista, id).id == id)
        comprobar("Binaria iterativa encuentra " + id, busqueda_binaria_iterativa(lista, id).id == id)
        comprobar("Binaria recursiva encuentra " + id, busqueda_binaria_recursiva(lista, id).id == id)


def test_busqueda_inexistentes():

    lista = crear_catalogo()
    ordenar_insercion_lista(lista)

    ids = ["C000", "C003", "C099"]

    for id in ids:

        comprobar("Secuencial no encuentra " + id, busqueda_secuencial(lista, id) is None)
        comprobar("Binaria iterativa no encuentra " + id, busqueda_binaria_iterativa(lista, id) is None)
        comprobar("Binaria recursiva no encuentra " + id, busqueda_binaria_recursiva(lista, id) is None)

def test_busqueda_vacia():

    comprobar("Secuencial en lista vacia", busqueda_secuencial([], "C001") is None)
    comprobar("Binaria iterativa en lista vacia", busqueda_binaria_iterativa([], "C001") is None)
    comprobar("Binaria recursiva en lista vacia", busqueda_binaria_recursiva([], "C001") is None)


def test_busqueda_un_elemento():

    lista = [Cancion("C001", "A", "X", 10)]

    comprobar("Iterativa con un elemento (existe)", busqueda_binaria_iterativa(lista, "C001").id == "C001")
    comprobar("Recursiva con un elemento (existe)", busqueda_binaria_recursiva(lista, "C001").id == "C001")
    comprobar("Iterativa con un elemento (no existe)", busqueda_binaria_iterativa(lista, "C002") is None)
    comprobar("Recursiva con un elemento (no existe)", busqueda_binaria_recursiva(lista, "C002") is None)


def test_busqueda_extremos():

    lista = crear_catalogo()
    ordenar_insercion_lista(lista)

    comprobar("Iterativa encuentra el primero", busqueda_binaria_iterativa(lista, "C001").id == "C001")
    comprobar("Iterativa encuentra el ultimo", busqueda_binaria_iterativa(lista, "C007").id == "C007")
    comprobar("Recursiva encuentra el primero", busqueda_binaria_recursiva(lista, "C001").id == "C001")
    comprobar("Recursiva encuentra el ultimo", busqueda_binaria_recursiva(lista, "C007").id == "C007")



print("PRUEBAS DE ORDEN")
print(" ")
test_ordenar_normal()
test_ordenar_vacia()
test_ordenar_ya_ordenada()
test_ordenar_inversa()
test_ordenar_estable()
print(" ")

print("PRUEBAS DE BUSQUEDA")
print(" ")
test_busqueda_existentes()
test_busqueda_inexistentes()
test_busqueda_vacia()
test_busqueda_un_elemento()
test_busqueda_extremos()