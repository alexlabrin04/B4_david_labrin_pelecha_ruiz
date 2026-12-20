import sys
sys.path.insert(0, '.')

import time
import random

import matplotlib.pyplot as plt

from cancion import Cancion
from estructuras import ListaDoble
from algoritmos import busqueda_secuencial
from algoritmos import busqueda_binaria_iter

'''
Importante detallar que la idea general del código es del grupo, sin embargo
la implentación de time y de mathlib.pyplot ha sido hecha con ayuda de la 
Inteligencia Artificial
'''

tamanos = [500, 1000, 2000, 4000, 8000]
repeticiones = 5


# EXPERIMENTO 1: busqueda secuencial frente a binaria

tiempos_secuencial = []
tiempos_binaria = []

for m in tamanos:

    # Catalogo ya ordenado: los ids van de C100000 en adelante
    catalogo = []

    for i in range(m):

        id = "C" + str(100000 + i)
        catalogo.append(Cancion(id, "Titulo", "Artista", 200))

    # 500 ids que existen (empiezan por C) y 500 que no existen (empiezan por X)
    ids = []

    for i in range(500):

        numero = random.randint(0, m - 1)

        ids.append("C" + str(100000 + numero))
        ids.append("X" + str(100000 + numero))

    suma_secuencial = 0
    suma_binaria = 0

    for r in range(repeticiones):

        inicio = time.perf_counter()

        for id in ids:

            busqueda_secuencial(catalogo, id)

        final = time.perf_counter()
        suma_secuencial = suma_secuencial + (final - inicio)

        inicio = time.perf_counter()

        for id in ids:

            busqueda_binaria_iter(catalogo, id)

        final = time.perf_counter()
        suma_binaria = suma_binaria + (final - inicio)

    tiempos_secuencial.append(suma_secuencial / repeticiones)
    tiempos_binaria.append(suma_binaria / repeticiones)

print("EXPERIMENTO 1: 1000 busquedas (tiempo medio en segundos)")
print("m, secuencial, binaria")

for i in range(len(tamanos)):

    print(tamanos[i], tiempos_secuencial[i], tiempos_binaria[i])

plt.figure()
plt.plot(tamanos, tiempos_secuencial, marker = "o", label = "Secuencial")
plt.plot(tamanos, tiempos_binaria, marker = "o", label = "Binaria")
plt.xlabel("Canciones en el catalogo (m)")
plt.ylabel("Tiempo medio de 1000 busquedas (s)")
plt.legend()
plt.savefig("eficiencia/graficas/exp1_busqueda.png")
plt.close()

# Experimento 2: inserción frente a mergesort
import os, sys, time, random
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from estructuras import ListaDoble
from cancion import Cancion

def crear_lista(n, caso):
    lista = ListaDoble()
    for i in range(n):
        if caso == "ordenada":
            dur = i
        elif caso == "inversa":
            dur = n - i
        else:
            dur = random.randint(0, 100000)
        lista.insertar_final(Cancion("C" + str(i), "t", "a", dur))
    return lista

def medir(metodo, n, caso):
    mejor = None
    for _ in range(3):                      # repetimos y nos quedamos con el mejor tiempo
        lista = crear_lista(n, caso)
        inicio = time.perf_counter()
        getattr(lista, metodo)(lambda nodo: nodo.dato.duracion)
        t = time.perf_counter() - inicio
        if mejor is None or t < mejor:
            mejor = t
    return mejor

random.seed(1)
tamanyos = [250, 500, 1000, 2000, 4000]
casos = ["ordenada", "inversa", "aleatoria"]

print("caso;n;insercion(s);merge(s)")
tiempos_ins = {}
tiempos_mer = {}
for caso in casos:
    tiempos_ins[caso] = []
    tiempos_mer[caso] = []
    for n in tamanyos:
        ti = medir("ordenar_insercion", n, caso)
        tm = medir("ordenar_merge", n, caso)
        tiempos_ins[caso].append(ti)
        tiempos_mer[caso].append(tm)
        print(caso + ";" + str(n) + ";" + format(ti, ".5f") + ";" + format(tm, ".5f"))

# Gráficas: una por caso, con las dos ordenaciones
fig, ejes = plt.subplots(1, 3, figsize=(15, 4))
for i in range(3):
    caso = casos[i]
    ejes[i].plot(tamanyos, tiempos_ins[caso], marker="o", label="Inserción")
    ejes[i].plot(tamanyos, tiempos_mer[caso], marker="o", label="Mergesort")
    ejes[i].set_title("Lista " + caso)
    ejes[i].set_xlabel("Número de canciones (n)")
    ejes[i].set_ylabel("Tiempo (s)")
    ejes[i].legend()
    ejes[i].grid(True)
plt.tight_layout()

carpeta = os.path.dirname(os.path.abspath(__file__))
plt.savefig(os.path.join(carpeta, "grafica_exp2.png"), dpi=150)
print("Gráfica guardada en eficiencia/grafica_exp2.png")
plt.show()



# EXPERIMENTO 4: insertar en medio, ListaDoble frente a list.insert

tiempos_lista = []
tiempos_array = []
inserciones = 1000

for n in tamanos:

    suma_lista = 0
    suma_array = 0

    for r in range(repeticiones):

        # Se crean las dos estructuras con n elementos
        lista = ListaDoble()
        array = []

        for i in range(n):

            lista.insertar_final(i)
            array.append(i)

        # Se busca el nodo del medio ANTES de medir (suponemos que ya lo tenemos)
        nodo = lista.primero

        for i in range(n // 2):

            nodo = nodo.sig

        inicio = time.perf_counter()

        for i in range(inserciones):

            lista.insertar_despues(nodo, i)

        final = time.perf_counter()
        suma_lista = suma_lista + (final - inicio)

        inicio = time.perf_counter()

        for i in range(inserciones):

            array.insert(n // 2, i)

        final = time.perf_counter()
        suma_array = suma_array + (final - inicio)

    tiempos_lista.append(suma_lista / repeticiones)
    tiempos_array.append(suma_array / repeticiones)

print("EXPERIMENTO 4: 1000 inserciones en medio (tiempo medio en segundos)")
print("n, insertar_despues, list.insert")

for i in range(len(tamanos)):

    print(tamanos[i], tiempos_lista[i], tiempos_array[i])

plt.figure()
plt.plot(tamanos, tiempos_lista, marker = "o", label = "insertar_despues (lista doble)")
plt.plot(tamanos, tiempos_array, marker = "o", label = "list.insert (array)")
plt.xlabel("Tamano de la lista (n)")
plt.ylabel("Tiempo medio de 1000 inserciones (s)")
plt.legend()
plt.savefig("eficiencia/graficas/exp4_insertar_medio.png")
plt.close()
