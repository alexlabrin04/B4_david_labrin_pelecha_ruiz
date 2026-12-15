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

    def es_vacia(self) -> bool:
        return self.n == 0

    def __len__(self) -> int:
        return self.n

    def insertar_final(self, dato) -> Nodo:
        nuevo = Nodo(dato)
        if not isinstance(self.ultimo, Nodo):
            self.primero = nuevo
        else:
            nuevo.ant = self.ultimo
            self.ultimo.sig = nuevo
        self.ultimo = nuevo
        self.n += 1
        return nuevo
    
    def insertar_despues(self, nodo: Nodo, dato) -> Nodo:
        if nodo is None:
            raise ValueError("El nodo proporcionado es None.")
        nuevo = Nodo(dato)
        nuevo.ant = nodo
        nuevo.sig = nodo.sig
        if nodo.sig is not None:
            nodo.sig.ant = nuevo
        else:
            self.ultimo = nuevo
        nodo.sig = nuevo
        self.n += 1
        return nuevo
    
    def insertar_en(self, i: int, dato) -> Nodo:
        if i < 0 or i > self.n:
            raise IndexError("Índice fuera de rango.")
        if i == self.n:
            return self.insertar_final(dato)
        nodo_actual = self.primero
        for _ in range(i):
            nodo_actual = nodo_actual.sig
        nuevo = Nodo(dato)
        nuevo.ant = nodo_actual.ant
        nuevo.sig = nodo_actual
        if nodo_actual.ant is not None:
            nodo_actual.ant.sig = nuevo
        else:
            self.primero = nuevo
        nodo_actual.ant = nuevo
        self.n += 1
        return nuevo
    
    def eliminar(self, nodo: Nodo) -> None:
        if nodo is None:
            raise ValueError("El nodo proporcionado es None.")
        if nodo.ant is not None:
            nodo.ant.sig = nodo.sig
        else:
            self.primero = nodo.sig
        if nodo.sig is not None:
            nodo.sig.ant = nodo.ant
        else:
            self.ultimo = nodo.ant
        self.n -= 1
        
    def buscar(self, id: str) -> Nodo | None: # E1
        nodo_actual = self.primero
        while nodo_actual is not None:
            if isinstance(nodo_actual.dato, Cancion) and nodo_actual.dato.id == id:
                return nodo_actual
            nodo_actual = nodo_actual.sig
        return None

    def indice(self, nodo: Nodo) -> int:
        if nodo is None:
            raise ValueError("El nodo proporcionado es None.")
        indice = 0
        nodo_actual = self.primero
        while nodo_actual is not None:
            if nodo_actual == nodo:
                return indice
            nodo_actual = nodo_actual.sig
            indice += 1
        raise ValueError("El nodo no pertenece a la lista.")
    
    def duracion_total_rec(self) -> int: # D1
        def duracion_nodo(nodo: Nodo) -> int:
            if nodo is None:
                return 0
            if isinstance(nodo.dato, Cancion):
                return nodo.dato.duracion + duracion_nodo(nodo.sig)
            return duracion_nodo(nodo.sig)
        return duracion_nodo(self.primero)

    def duracion_total_iter(self) -> int: # D1 (comparación)
        total = 0
        nodo_actual = self.primero
        while nodo_actual is not None:
            if isinstance(nodo_actual.dato, Cancion):
                total += nodo_actual.dato.duracion
            nodo_actual = nodo_actual.sig
        return total

    def canciones_de(self, artista: str) -> list[str]: ... # D2
    def invertir(self) -> None: ... # D3
    def ordenar_insercion(self, clave) -> None: ... # F2
    def ordenar_merge(self, clave) -> None: ... # F3, D5

# Clase Cola
class Cola:
    def __init__(self):
        self.__elementos = []

    def encolar(self, x) -> None:
        self.__elementos.append(x)

    def desencolar(self):
        if self.es_vacia():
            # IndexError si está vacía
            raise IndexError('Cola vacía. No se puede desencolar.')
        return self.__elementos.pop(0)
    
    def frente(self):
        if self.es_vacia():
            raise IndexError('Cola vacía. No se puede ver el frente.')
        return self.__elementos[0]

    def es_vacia(self) -> bool:
        return len(self) == 0
    
    def __len__(self) -> int:
        return len(self.__elementos)

# Clase Pila
class Pila:
    def __init__(self, nombre=""):
        self.nombre = nombre
        self.elementos = []

    def tamanyo(self) -> int:
        return len(self.elementos)

    def cima(self):
        if len(self.elementos) > 0:
            return self.elementos[-1]
        return None

    def apilar(self, d) -> None:
        self.elementos.append(d)

    def desapilar(self):
        if self.es_vacia():
            return None
        return self.elementos.pop()

    def es_vacia(self) -> bool:
        return len(self.elementos) == 0

    def __str__(self):
        if self.es_vacia():
            return "Está vacía"
        # Mostramos de abajo (índice 0) a arriba (último índice)
        return "[ " + ", ".join(str(d) for d in self.elementos) + " ]"