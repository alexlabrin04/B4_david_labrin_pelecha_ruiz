import sys

from algoritmos import busqueda_binaria_iter, ordenar_insercion_array
from estructuras import ListaDoble, Pila, Cola

# Convierte la duración en segundos a minutos y segundos.
# Si supera una hora, también muestra las horas.
def formatear_duracion(segundos):
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    seg = segundos % 60
    if horas > 0:
        return f"{horas}:{minutos:02d}:{seg:02d}"
    return f"{minutos}:{seg:02d}"

# Diccionario que permite elegir el atributo por el que ordenar las canciones.
CLAVES = {
    "titulo": lambda c: c.titulo,
    "artista": lambda c: c.artista,
    "duracion": lambda c: c.duracion,
}

class Reproductor:
    """Gestiona la lista de reproducción y los comandos disponibles."""

    def __init__(self, catalogo):
        # El catálogo se ordena por ID para poder utilizar búsqueda binaria.
        self.catalogo = catalogo
        ordenar_insercion_array(self.catalogo)

        # Estructuras utilizadas para guardar el estado del reproductor.
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()

        # Relaciona cada comando con la función que debe ejecutarse.
        self._comandos = {
            "AGREGAR": self._agregar, "INSERTAR": self._insertar,
            "SIGUIENTE": self._siguiente, "ANTERIOR": self._anterior,
            "ELIMINAR": self._eliminar, "DESHACER": self._deshacer,
            "IR_A": self._ir_a, "PEDIR": self._pedir,
            "PROCESAR": self._procesar, "BUSCAR_ARTISTA": self._buscar_artista,
            "DURACION": self._duracion, "ORDENAR": self._ordenar,
            "INVERTIR": self._invertir, "HISTORIAL": self._historial,
            "MOSTRAR": self._mostrar,
        }

    # Ejecuta el comando introducido por el usuario.
    def ejecutar(self, linea):
        partes = linea.strip().split(None, 1)
        if not partes:
            return

        nombre = partes[0]
        argumento = partes[1].strip() if len(partes) > 1 else ""

        # Busca el comando en el diccionario y lo ejecuta.
        comando = self._comandos.get(nombre)
        if comando is None:
            print(f"Comando desconocido: {nombre}")
            return

        comando(argumento)

    # Busca una canción en el catálogo utilizando búsqueda binaria.
    def _del_catalogo(self, id):
        cancion = busqueda_binaria_iter(self.catalogo, id) if id else None
        if cancion is None:
            print(f"Error: {id} no existe en el catálogo")
        return cancion

    # Cambia la canción actual, la añade al historial y muestra cuál suena.
    def _sonar(self, nodo):
        self.actual = nodo
        self.historial.apilar(nodo.dato)
        print(f"Sonando: {nodo.dato}")

    # Comprueba si es seguro utilizar los métodos recursivos.
    # Si la lista es demasiado grande, se utilizan las versiones iterativas.
    def _cabe_en_recursion(self):
        return len(self.lista) < sys.getrecursionlimit() - 100

    # Añade una canción al final de la lista.
    def _agregar(self, id):
        cancion = self._del_catalogo(id)
        if cancion is None:
            return

        nodo = self.lista.insertar_final(cancion)

        # Si es la primera canción, pasa a ser la actual, pero no empieza a sonar.
        if self.actual is None:
            self.actual = nodo

        print(f"Añadida: {cancion}")

    # Inserta una canción justo después de la canción actual.
    def _insertar(self, id):
        cancion = self._del_catalogo(id)
        if cancion is None:
            return

        if self.actual is None:
            self.actual = self.lista.insertar_final(cancion)
        else:
            self.lista.insertar_despues(self.actual, cancion)

        print(f"Insertada tras la actual: {cancion}")

    # Pasa a la siguiente canción de la lista.
    def _siguiente(self, _):
        if self.actual is None:
            print("Lista vacía")

        # Si estamos en la última canción, no se puede avanzar.
        elif self.actual.sig is None:
            print(f"Fin de la lista. Sigue sonando: {self.actual.dato}")
        else:
            self._sonar(self.actual.sig)

    # Pasa a la canción anterior.
    def _anterior(self, _):
        if self.actual is None:
            print("Lista vacía")

        # Si estamos en la primera canción, no se puede retroceder.
        elif self.actual.ant is None:
            print(f"Inicio de la lista. Sigue sonando: {self.actual.dato}")
        else:
            self._sonar(self.actual.ant)

    # Elimina la canción que está sonando en ese momento.
    def _eliminar(self, _):
        if self.actual is None:
            print("Lista vacía")
            return

        nodo = self.actual

        # Guardamos la canción y su posición para poder recuperarla después.
        posicion = self.lista.indice(nodo)
        self.deshacer.apilar((nodo.dato, posicion))

        # Después de eliminarla, se selecciona la siguiente o la anterior.
        nuevo = nodo.sig if nodo.sig is not None else nodo.ant

        self.lista.eliminar(nodo)
        print(f"Eliminada: {nodo.dato}")

        if nuevo is None:
            self.actual = None
            print("Lista vacía")
        else:
            self._sonar(nuevo)

    # Recupera la última canción eliminada.
    def _deshacer(self, _):
        if self.deshacer.es_vacia():
            print("Nada que deshacer")
            return

        cancion, posicion = self.deshacer.desapilar()

        # Si la posición ya no existe, se añade al final de la lista.
        if posicion >= len(self.lista):
            posicion = len(self.lista)
            nodo = self.lista.insertar_final(cancion)
        else:
            nodo = self.lista.insertar_en(posicion, cancion)

        # Si la lista estaba vacía, la canción restaurada pasa a ser la actual.
        if self.actual is None:
            self.actual = nodo

        print(f"Restaurada: {cancion} en posición {posicion + 1}")

    # Busca una canción por su ID dentro de la lista y la reproduce.
    def _ir_a(self, id):
        if self._del_catalogo(id) is None:
            return

        nodo = self.lista.buscar(id)

        if nodo is None:
            print(f"{id} no está en la lista")
        else:
            self._sonar(nodo)

    # Añade una canción a la cola de peticiones.
    def _pedir(self, id):
        cancion = self._del_catalogo(id)
        if cancion is None:
            return

        self.peticiones.encolar(cancion)
        print(f"Petición registrada: {id} (en cola: {len(self.peticiones)})")

    # Procesa todas las peticiones pendientes y las añade al final de la lista.
    def _procesar(self, _):
        k = 0

        while not self.peticiones.es_vacia():
            nodo = self.lista.insertar_final(self.peticiones.desencolar())

            # Si no había ninguna canción actual, seleccionamos la primera.
            if self.actual is None:
                self.actual = nodo

            k += 1

        print(f"Procesadas {k} peticiones")

    # Muestra las canciones de un artista concreto.
    def _buscar_artista(self, artista):
        # Elegimos la versión recursiva o iterativa según el tamaño de la lista.
        if self._cabe_en_recursion():
            ids = self.lista.canciones_de(artista)
        else:
            ids = self.lista.canciones_de_iter(artista)

        if ids:
            print(f"Canciones de {artista}: {', '.join(ids)}")
        else:
            print(f"Ninguna canción de {artista}")

    # Calcula y muestra la duración total de la lista.
    def _duracion(self, _):
        if self._cabe_en_recursion():
            total = self.lista.duracion_total_rec()
        else:
            total = self.lista.duracion_total_iter()

        print(f"Duración total: {formatear_duracion(total)} "
              f"({len(self.lista)} canciones)")

    # Ordena las canciones por título, artista o duración.
    def _ordenar(self, argumento):
        partes = argumento.split()

        # Comprueba que los argumentos sean correctos.
        if (len(partes) != 2 or partes[0] not in CLAVES
                or partes[1] not in ("INSERCION", "MERGE")):
            print("Error: uso: ORDENAR titulo|artista|duracion INSERCION|MERGE")
            return

        campo, algoritmo = partes

        # Ejecuta el algoritmo de ordenación seleccionado.
        if algoritmo == "INSERCION":
            self.lista.ordenar_insercion(CLAVES[campo])
        else:
            self.lista.ordenar_merge(CLAVES[campo])

        print(f"Lista ordenada por {campo} ({algoritmo})")

    # Invierte el orden de las canciones de la lista.
    def _invertir(self, _):
        # Se utiliza la versión iterativa si la lista es demasiado grande.
        if self._cabe_en_recursion():
            self.lista.invertir()
        else:
            self.lista.invertir_iter()

        print("Lista invertida")

    # Muestra las últimas canciones reproducidas sin modificar el historial.
    def _historial(self, argumento):
        try:
            n = int(argumento)
        except ValueError:
            print("Error: argumento no válido")
            return

        # Limitamos el número de canciones al tamaño real del historial.
        k = min(max(n, 0), len(self.historial))

        auxiliar = Pila()
        ids = []

        # Pasamos temporalmente los elementos a otra pila para consultarlos.
        for _ in range(k):
            cancion = self.historial.desapilar()
            ids.append(cancion.id)
            auxiliar.apilar(cancion)

        # Devolvemos los elementos a la pila original para conservar su orden.
        while not auxiliar.es_vacia():
            self.historial.apilar(auxiliar.desapilar())

        print(f"Historial (últimas {k}): {', '.join(ids)}".rstrip())

    # Muestra todas las canciones de la lista y señala cuál es la actual.
    def _mostrar(self, _):
        if self.lista.es_vacia():
            print("(lista vacía)")
            return

        print(f"Lista ({len(self.lista)} canciones):")

        nodo = self.lista.primero
        i = 1

        # Recorremos la lista mediante las referencias a los siguientes nodos.
        while nodo is not None:
            marca = "*" if nodo is self.actual else " "
            print(f"{marca} {i}. {nodo.dato}")
            nodo = nodo.sig
            i += 1
