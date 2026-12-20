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




print("PRUEBAS DE ORDEN")
test_ordenar_normal()
test_ordenar_vacia()
test_ordenar_ya_ordenada()
test_ordenar_inversa()