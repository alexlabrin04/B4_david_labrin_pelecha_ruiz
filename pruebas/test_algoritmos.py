'''
Esto lo único que hace es buscar los módulos 
en el directorio actual, para que pueda importar cancion y algoritmos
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