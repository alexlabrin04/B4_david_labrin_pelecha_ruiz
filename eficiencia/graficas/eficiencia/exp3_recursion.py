# Experimento 3: D1 recursiva frente a iterativa
import os, sys, time
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from estructuras import ListaDoble
from cancion import Cancion

def crear_lista(n):
    lista = ListaDoble()
    for i in range(n):
        lista.insertar_final(Cancion("C" + str(i), "t", "a", 200))
    return lista

def medir(metodo, lista):
    mejor = None
    for _ in range(5):
        inicio = time.perf_counter()
        getattr(lista, metodo)()
        t = time.perf_counter() - inicio
        if mejor is None or t < mejor:
            mejor = t
    return mejor

limite = sys.getrecursionlimit()
print("Límite de recursión de Python:", limite)
print("n;recursiva(s);iterativa(s)")

tamanyos = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 2000, 5000]
n_rec = []        # tamaños en los que la recursiva funcionó
t_rec = []
n_iter = []
t_iter = []
n_fallo = []      # tamaños en los que la recursiva dio RecursionError

for n in tamanyos:
    lista = crear_lista(n)
    ti = medir("duracion_total_iter", lista)
    n_iter.append(n)
    t_iter.append(ti)
    try:
        tr = medir("duracion_total_rec", lista)
        n_rec.append(n)
        t_rec.append(tr)
        print(str(n) + ";" + format(tr, ".6f") + ";" + format(ti, ".6f"))
    except RecursionError:
        n_fallo.append(n)
        print(str(n) + ";RecursionError;" + format(ti, ".6f"))

# Gráfica: tiempo de cada versión; las X rojas marcan donde falla la recursiva
plt.figure(figsize=(9, 5))
plt.plot(n_rec, t_rec, marker="o", label="Recursiva")
plt.plot(n_iter, t_iter, marker="o", label="Iterativa")
if len(n_fallo) > 0:
    plt.scatter(n_fallo, [0] * len(n_fallo), color="red", marker="x", s=80,
                label="RecursionError (recursiva)")
    plt.axvline(n_fallo[0], color="red", linestyle="--", alpha=0.4)
plt.title("D1: duración total, recursiva frente a iterativa")
plt.xlabel("Número de canciones (n)")
plt.ylabel("Tiempo (s)")
plt.legend()
plt.grid(True)
plt.tight_layout()

carpeta = os.path.dirname(os.path.abspath(__file__))
plt.savefig(os.path.join(carpeta, "grafica_exp3.png"), dpi=150)
print("Gráfica guardada en eficiencia/grafica_exp3.png")
plt.show()
