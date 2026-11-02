# Clase Nodo
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.play = None
        self.pause = None
        self.ant = None
        self.sig = None

# Clase ListaDoble
class ListaDoble:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0

    def es_vacia(self) -> bool: ...
    def __len__(self) -> int: ...
    def insertar_final(self, dato) -> Nodo: ...
    def insertar_despues(self, nodo: Nodo, dato) -> Nodo: ...
    def insertar_en(self, i: int, dato) -> Nodo: ...
    def eliminar(self, nodo: Nodo) -> None: ...
    def buscar(self, id: str) -> Nodo | None: ... # E1
    def indice(self, nodo: Nodo) -> int: ...
    def duracion_total_rec(self) -> int: ... # D1
    def duracion_total_iter(self) -> int: ... # D1 (comparación)
    def canciones_de(self, artista: str) -> list[str]: ... # D2
    def invertir(self) -> None: ... # D3
    def ordenar_insercion(self, clave) -> None: ... # F2
    def ordenar_merge(self, clave) -> None: ... # F3, D5

# Clase Cola
class Cola:
    def encolar(self, x) -> None: ...
    def desencolar(self): ... # IndexError si está vacía
    def frente(self): ...
    def esta_vacia(self) -> bool: ...
    def __len__(self) -> int: ...

# Clase Pila
class Pila:
    def __init__(self, nombre=""):
        self.nombre = nombre
        self.elementos = []

    def tamanyo(self):
        return len(self.elementos)

    def cima(self):
        if len(self.elementos) > 0:
            return self.elementos[-1]
        return None

    def apilar(self, d):
        self.elementos.append(d)

    def desapilar(self):
        if self.esta_vacia():
            return None
        return self.elementos.pop()

    def esta_vacia(self):
        return len(self.elementos) == 0

    def __str__(self):
        if self.esta_vacia():
            return "Está vacía"
        # Mostramos de abajo (índice 0) a arriba (último índice)
        return "[ " + ", ".join(str(d) for d in self.elementos) + " ]"