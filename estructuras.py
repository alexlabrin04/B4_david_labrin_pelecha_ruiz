# Implementación de ListaDoble (adaptación de ListaEnlazada) y estructuras Pila y Cola hechas en clase.


class Nodo:
    def __init__(self, dato):
        # Guarda el elemento y los punteros a los nodos anterior y siguiente
        self.dato = dato
        self.ant = None
        self.sig = None


class ListaDoble:
    def __init__(self):
        # Extremos de la lista doblemente enlazada y contador de nodos
        self.primero = None
        self.ultimo = None
        self.n = 0

    def es_vacia(self):
        # Comprueba si la lista no tiene elementos
        return self.n == 0

    def __len__(self):
        # Devuelve el número de elementos para len(lista)
        return self.n

    def insertar_final(self, dato):
        # Crea un nodo y lo añade al final de la lista
        nuevo = Nodo(dato)

        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo
        else:
            nuevo.ant = self.ultimo
            self.ultimo.sig = nuevo
            self.ultimo = nuevo

        self.n += 1
        return nuevo

    def insertar_despues(self, nodo, dato):
        # Inserta un nodo nuevo justo después de `nodo`
        if nodo is None:
            if self.primero is None:
                return self.insertar_final(dato)
            return print("El nodo no es válido")

        nuevo = Nodo(dato)
        nuevo.ant = nodo
        nuevo.sig = nodo.sig

        if nodo.sig is not None:
            nodo.sig.ant = nuevo
        else:
            # Si no había siguiente, el nuevo nodo pasa a ser el último
            self.ultimo = nuevo

        nodo.sig = nuevo
        self.n += 1
        return nuevo

    def insertar_en(self, i, dato):
        # Inserta un elemento en el índice `i`
        if i < 0 or i > self.n:
            return print("La posición no es válida")

        if i == self.n:
            return self.insertar_final(dato)

        if i == 0:
            nuevo = Nodo(dato)
            nuevo.sig = self.primero
            self.primero.ant = nuevo
            self.primero = nuevo
            self.n += 1
            return nuevo

        # Recorre hasta el nodo previo a la posición destino
        nodo_anterior = self.primero
        contador = 0
        while contador < i - 1:
            nodo_anterior = nodo_anterior.sig
            contador += 1

        return self.insertar_despues(nodo_anterior, dato)

    def eliminar(self, nodo):
        # Desenlaza y elimina `nodo` ajustando los extremos si hace falta
        if nodo is None:
            return print("El nodo no es válido")

        if nodo.ant is None:
            self.primero = nodo.sig
        else:
            nodo.ant.sig = nodo.sig

        if nodo.sig is None:
            self.ultimo = nodo.ant
        else:
            nodo.sig.ant = nodo.ant

        # Limpia enlaces del nodo retirado
        nodo.ant = None
        nodo.sig = None
        self.n -= 1

    def buscar(self, id):
        # Busca el primer nodo cuyo `dato.id` coincida con `id`
        nodo_actual = self.primero
        while nodo_actual is not None:
            if nodo_actual.dato.id == id:
                return nodo_actual
            nodo_actual = nodo_actual.sig
        return None

    def indice(self, nodo):
        # Devuelve la posición de `nodo` dentro de la lista
        if nodo is None:
            return print("El nodo no es válido")

        contador = 0
        nodo_actual = self.primero
        while nodo_actual is not None:
            if nodo_actual == nodo:
                return contador
            nodo_actual = nodo_actual.sig
            contador += 1

        return print("El nodo no está en la lista")

    def duracion_total_rec(self):
        # Calcula la suma de `duracion` de forma recursiva
        def suma(nodo):
            if nodo is None:
                return 0
            return nodo.dato.duracion + suma(nodo.sig)

        return suma(self.primero)

    def duracion_total_iter(self):
        # Calcula la suma de `duracion` de forma iterativa
        total = 0
        nodo_actual = self.primero
        while nodo_actual is not None:
            total += nodo_actual.dato.duracion
            nodo_actual = nodo_actual.sig
        return total

    def canciones_de(self, artista):
        # Recoge los `id` de las canciones que pertenecen a `artista`
        resultado = []

        def recorrer(nodo):
            if nodo is None:
                return
            if nodo.dato.artista == artista:
                resultado.append(nodo.dato.id)
            recorrer(nodo.sig)

        recorrer(self.primero)
        return resultado

    def invertir(self):
        # Intercambia `sig` y `ant` en cada nodo y luego invierte primero/último
        def invertir_nodo(nodo):
            if nodo is None:
                return
            siguiente = nodo.sig
            nodo.sig, nodo.ant = nodo.ant, nodo.sig
            invertir_nodo(siguiente)

        invertir_nodo(self.primero)
        self.primero, self.ultimo = self.ultimo, self.primero

    def ordenar_insercion(self, clave):
        # Ordena la lista en su lugar según el criterio `clave(nodo)`
        if self.primero is None or self.primero.sig is None:
            return

        ultimo_ordenado = self.primero
        actual = self.primero.sig

        while actual is not None:
            siguiente = actual.sig

            if not (clave(actual) < clave(ultimo_ordenado)):
                # Si ya va después del último ordenado, solo avanza el límite
                ultimo_ordenado = actual
            else:
                # Extrae `actual` de su posición actual
                ultimo_ordenado.sig = siguiente
                if siguiente is not None:
                    siguiente.ant = ultimo_ordenado

                # Retrocede para encontrar el punto de inserción
                p = ultimo_ordenado
                while p is not None and clave(actual) < clave(p):
                    p = p.ant

                if p is None:
                    # Inserta al inicio de la lista
                    actual.ant = None
                    actual.sig = self.primero
                    self.primero.ant = actual
                    self.primero = actual
                else:
                    # Inserta justo después de `p`
                    actual.ant = p
                    actual.sig = p.sig
                    p.sig.ant = actual
                    p.sig = actual

            actual = siguiente

        self.ultimo = ultimo_ordenado

    # Nueva implementación: ordenación por mezcla (merge sort)
    def ordenar_merge(self, clave):
        # Localiza el nodo anterior al punto medio de la sublista
        def mitad(cabeza):
            lento = cabeza
            rapido = cabeza.sig
            while rapido is not None and rapido.sig is not None:
                lento = lento.sig
                rapido = rapido.sig.sig
            return lento

        # Fusiona dos sublistas ordenadas según `clave`
        def mezclar(izq, der):
            if izq is None:
                return der
            if der is None:
                return izq

            if not (clave(der) < clave(izq)):
                cabeza = izq
                izq = izq.sig
            else:
                cabeza = der
                der = der.sig

            cola = cabeza
            while izq is not None and der is not None:
                if not (clave(der) < clave(izq)):
                    cola.sig = izq
                    izq = izq.sig
                else:
                    cola.sig = der
                    der = der.sig
                cola = cola.sig

            # Adjunta los nodos restantes de la sublista no vacía
            cola.sig = izq if izq is not None else der
            return cabeza

        # Divide recursivamente hasta casos base y mezcla
        def ordenar(cabeza):
            if cabeza is None or cabeza.sig is None:
                return cabeza

            medio = mitad(cabeza)
            segunda = medio.sig
            medio.sig = None  # Separa ambas mitades

            return mezclar(ordenar(cabeza), ordenar(segunda))

        self.primero = ordenar(self.primero)

        # Reconstruye los enlaces `ant` y fija `self.ultimo`
        anterior = None
        nodo = self.primero
        while nodo is not None:
            nodo.ant = anterior
            anterior = nodo
            nodo = nodo.sig

        self.ultimo = anterior


class NodoSimple:
    def __init__(self, dato):
        # Nodo simplemente enlazado para Pila y Cola
        self.dato = dato
        self.sig = None


class Pila:
    def __init__(self):
        # Pila LIFO basada en nodos simples
        self.nodo_cima = None
        self.n = 0

    def apilar(self, x):
        # Coloca un nuevo elemento en la cima
        nuevo = NodoSimple(x)
        nuevo.sig = self.nodo_cima
        self.nodo_cima = nuevo
        self.n += 1

    def desapilar(self):
        # Retira y devuelve el elemento de la cima
        if self.es_vacia():
            return print("Pila vacia. No se puede desapilar.")

        viejo = self.nodo_cima
        valor = viejo.dato
        self.nodo_cima = viejo.sig
        viejo.sig = None
        self.n -= 1
        return valor

    def cima(self):
        # Devuelve el valor de la cima sin eliminarlo
        if self.es_vacia():
            return print("Pila vacia. No hay cima.")
        return self.nodo_cima.dato

    def es_vacia(self):
        return self.n == 0

    def __len__(self):
        return self.n


class Cola:
    def __init__(self):
        # Cola FIFO basada en nodos simples
        self.nodo_frente = None
        self.nodo_final = None
        self.n = 0

    def __len__(self):
        return self.n

    def encolar(self, x):
        # Añade un elemento al final de la cola
        nuevo = NodoSimple(x)

        if self.nodo_final is None:
            self.nodo_frente = nuevo
            self.nodo_final = nuevo
        else:
            self.nodo_final.sig = nuevo
            self.nodo_final = nuevo

        self.n += 1

    def desencolar(self):
        # Retira y devuelve el primer elemento de la cola
        if self.es_vacia():
            return print("Cola vacia. No se puede desencolar.")

        viejo = self.nodo_frente
        valor = viejo.dato
        self.nodo_frente = viejo.sig

        if self.nodo_frente is None:
            self.nodo_final = None

        viejo.sig = None
        self.n -= 1
        return valor

    def frente(self):
        # Devuelve el primer elemento sin eliminarlo
        if self.es_vacia():
            return print("Cola vacia. No hay frente.")
        return self.nodo_frente.dato

    def es_vacia(self):
        return self.n == 0
