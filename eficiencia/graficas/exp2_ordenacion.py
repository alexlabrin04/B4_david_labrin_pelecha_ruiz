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
