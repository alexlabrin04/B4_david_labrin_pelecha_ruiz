class Nodo:

    def __init__(self, dato):

        self.dato = dato
        self.ant = None
        self.sig = None

class ListaDoble: 

    def __init__(self):

        self.primero = None
        self.ultimo = None
        self.n = 0

    def es_vacia(self):

        return self.n == 0

    def __len__(self):

        return self.n

    def insertar_final(self, dato):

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

            self.ultimo = nuevo

        nodo.sig = nuevo
        self.n += 1

        return nuevo

    def insertar_en(self, i, dato):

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

        nodo_anterior = self.primero
        contador = 0

        while contador < i - 1:

            nodo_anterior = nodo_anterior.sig
            contador += 1

        return self.insertar_despues(nodo_anterior, dato)

    def eliminar(self, nodo):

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

        nodo.ant = None
        nodo.sig = None
        self.n -= 1

    def buscar(self, id):

        nodo_actual = self.primero

        while nodo_actual is not None:

            if nodo_actual.dato.id == id:

                return nodo_actual

            nodo_actual = nodo_actual.sig

        return None

    def indice(self, nodo):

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

    def duracion_total_rec(self):  # D1 recursiva

        def suma(nodo):

            if nodo is None:        

                return 0

            return nodo.dato.duracion + suma(nodo.sig)

        return suma(self.primero)

    def duracion_total_iter(self):  # D1 iterativa

        total = 0
        nodo_actual = self.primero

        while nodo_actual is not None:

            total += nodo_actual.dato.duracion
            nodo_actual = nodo_actual.sig

        return total

    def canciones_de(self, artista):  # D2 recursiva

        resultado = []

        def recorrer(nodo):

            if nodo is None:       

                return

            if nodo.dato.artista == artista:

                resultado.append(nodo.dato.id)

            recorrer(nodo.sig)

        recorrer(self.primero)

        return resultado

    def canciones_de_iter(self, artista):  # D2 iterativa

        resultado = []
        nodo_actual = self.primero

        while nodo_actual is not None:

            if nodo_actual.dato.artista == artista:

                resultado.append(nodo_actual.dato.id)

            nodo_actual = nodo_actual.sig

        return resultado

    def invertir(self):  # D3 recursiva

        def invertir_nodo(nodo):

            if nodo is None:

                return

            siguiente = nodo.sig
            nodo.sig, nodo.ant = nodo.ant, nodo.sig
            invertir_nodo(siguiente)

        invertir_nodo(self.primero)

        self.primero, self.ultimo = self.ultimo, self.primero

    def invertir_iter(self):  # D3 iterativa

        nodo_actual = self.primero

        while nodo_actual is not None:

            siguiente = nodo_actual.sig
            nodo_actual.sig, nodo_actual.ant = nodo_actual.ant, nodo_actual.sig
            nodo_actual = siguiente

        self.primero, self.ultimo = self.ultimo, self.primero

    def ordenar_insercion(self, clave):  # F2

        if self.primero is None or self.primero.sig is None:

            return

        ultimo_ordenado = self.primero
        actual = self.primero.sig

        while actual is not None:

            siguiente = actual.sig

            if not (clave(actual.dato) < clave(ultimo_ordenado.dato)):

                ultimo_ordenado = actual

            else:

                ultimo_ordenado.sig = siguiente

                if siguiente is not None:

                    siguiente.ant = ultimo_ordenado

                p = ultimo_ordenado

                while p is not None and clave(actual.dato) < clave(p.dato):

                    p = p.ant

                if p is None:

                    actual.ant = None
                    actual.sig = self.primero
                    self.primero.ant = actual
                    self.primero = actual

                else:

                    actual.ant = p
                    actual.sig = p.sig
                    p.sig.ant = actual
                    p.sig = actual

            actual = siguiente

        self.ultimo = ultimo_ordenado

    def ordenar_merge(self, clave):  # F3, D5

        def mitad(cabeza):

            lento = cabeza
            rapido = cabeza.sig

            while rapido is not None and rapido.sig is not None:

                lento = lento.sig
                rapido = rapido.sig.sig

            return lento

        def mezclar(izq, der):

            if izq is None:

                return der

            if der is None:

                return izq

            if not (clave(der.dato) < clave(izq.dato)):

                cabeza = izq
                izq = izq.sig

            else:

                cabeza = der
                der = der.sig

            cola = cabeza

            while izq is not None and der is not None:

                if not (clave(der.dato) < clave(izq.dato)):

                    cola.sig = izq
                    izq = izq.sig

                else:

                    cola.sig = der
                    der = der.sig

                cola = cola.sig

            if izq is not None:

                cola.sig = izq

            else:

                cola.sig = der

            return cabeza

        def ordenar(cabeza):

            if cabeza is None or cabeza.sig is None:

                return cabeza

            medio = mitad(cabeza)
            segunda = medio.sig
            medio.sig = None

            return mezclar(ordenar(cabeza), ordenar(segunda))

        self.primero = ordenar(self.primero)

        anterior = None
        nodo = self.primero

        while nodo is not None:

            nodo.ant = anterior
            anterior = nodo
            nodo = nodo.sig

        self.ultimo = anterior


class NodoSimple:

    def __init__(self, dato):

        self.dato = dato
        self.sig = None


class Pila:

    def __init__(self):

        self.nodo_cima = None
        self.n = 0

    def apilar(self, x):

        nuevo = NodoSimple(x)

        nuevo.sig = self.nodo_cima
        self.nodo_cima = nuevo
        self.n += 1

    def desapilar(self):

        if self.es_vacia():

            return print("Pila vacia. No se puede desapilar.")

        viejo = self.nodo_cima
        valor = viejo.dato

        self.nodo_cima = viejo.sig
        viejo.sig = None
        self.n -= 1

        return valor

    def cima(self):

        if self.es_vacia():

            return print("Pila vacia. No hay cima.")

        return self.nodo_cima.dato

    def es_vacia(self):

        return self.n == 0

    def __len__(self):

        return self.n


class Cola:

    def __init__(self):

        self.nodo_frente = None
        self.nodo_final = None
        self.n = 0

    def __len__(self):

        return self.n

    def encolar(self, x):

        nuevo = NodoSimple(x)

        if self.nodo_final is None:

            self.nodo_frente = nuevo
            self.nodo_final = nuevo

        else:

            self.nodo_final.sig = nuevo
            self.nodo_final = nuevo

        self.n += 1

    def desencolar(self):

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

        if self.es_vacia():

            return print("Cola vacia. No hay frente.")

        return self.nodo_frente.dato

    def es_vacia(self):

        return self.n == 0
