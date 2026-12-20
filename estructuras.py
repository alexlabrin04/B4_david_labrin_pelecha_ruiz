class Nodo:

    def __init__(self, dato):

        self.dato = dato
        self.ant = None
        self.sig = None


class ListaDoble: 

    def __init__(self):

        self.primero = None
        self.ultimo = None
        self.tamano = 0


    def es_vacia(self):

        return self.tamano == 0


    def __len__(self):

        return self.tamano


    def insertar_final(self, dato):

        nuevo = Nodo(dato)

        if self.primero is None:

            self.primero = nuevo
            self.ultimo = nuevo

        else:

            nuevo.ant = self.ultimo
            self.ultimo.sig = nuevo
            self.ultimo = nuevo

        self.tamano += 1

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
        self.tamano += 1

        return nuevo


    def insertar_en(self, i, dato):

        if i < 0 or i > self.tamano:

            return print("La posición no es válida")

        if i == self.tamano:

            return self.insertar_final(dato)

        if i == 0:

            nuevo = Nodo(dato)

            nuevo.sig = self.primero
            self.primero.ant = nuevo
            self.primero = nuevo
            self.tamano += 1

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
        self.tamano -= 1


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


class NodoSimple:

    def __init__(self, dato):

        self.dato = dato
        self.sig = None


class Pila:

    def __init__(self):

        self.nodo_cima = None
        self.tamano = 0


    def apilar(self, x):

        nuevo = NodoSimple(x)

        nuevo.sig = self.nodo_cima
        self.nodo_cima = nuevo
        self.tamano += 1


    def desapilar(self):

        if self.es_vacia():

            return print("Pila vacia. No se puede desapilar.")

        viejo = self.nodo_cima
        valor = viejo.dato

        self.nodo_cima = viejo.sig
        viejo.sig = None
        self.tamano -= 1

        return valor


    def cima(self):

        if self.es_vacia():

            return print("Pila vacia. No hay cima.")

        return self.nodo_cima.dato


    def es_vacia(self):

        return self.tamano == 0


    def __len__(self):

        return self.tamano


class Cola:

    def __init__(self):

        self.nodo_cima = None
        self.nodo_final = None
        self.tamano = 0

    def __len__(self):

        return self.tamano


    def encolar(self, x):

        nuevo = NodoSimple(x)

        if self.nodo_final is None:

            self.nodo_cima = nuevo
            self.nodo_final = nuevo

        else:

            self.nodo_final.sig = nuevo
            self.nodo_final = nuevo

        self.tamano += 1


    def desencolar(self):

        if self.es_vacia():

            return print("Cola vacia. No se puede desencolar.")

        viejo = self.nodo_cima
        valor = viejo.dato

        self.nodo_cima = viejo.sig

        if self.nodo_cima is None:

            self.nodo_final = None

        viejo.sig = None
        self.tamano -= 1

        return valor


    def cima(self):

        if self.es_vacia():

            return print("Cola vacia. No hay cima.")

        return self.nodo_cima.dato


    def es_vacia(self):

        return self.tamano == 0


