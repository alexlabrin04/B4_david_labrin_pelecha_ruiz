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

