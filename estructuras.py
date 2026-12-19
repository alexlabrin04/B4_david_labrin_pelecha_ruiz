class Nodo:

    def __init__(self, dato):

        self.dato = dato
        self.anterior = None
        self.siguiente = None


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

            nuevo.anterior = self.ultimo
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo

        self.tamano += 1

        return nuevo


    def insertar_despues(self, nodo, dato):

        if nodo is None:

            if self.primero is None:

                return self.insertar_final(dato)

            return print("El nodo no es válido")

        nuevo = Nodo(dato)

        nuevo.anterior = nodo
        nuevo.siguiente = nodo.siguiente

        if nodo.siguiente is not None:

            nodo.siguiente.anterior = nuevo

        else:

            self.ultimo = nuevo

        nodo.siguiente = nuevo
        self.tamano += 1

        return nuevo


    def insertar_en(self, i, dato):

        if i < 0 or i > self.tamano:

            return print("La posición no es válida")

        if i == self.tamano:

            return self.insertar_final(dato)

        if i == 0:

            nuevo = Nodo(dato)

            nuevo.siguiente = self.primero
            self.primero.anterior = nuevo
            self.primero = nuevo
            self.tamano += 1

            return nuevo

        nodo_anterior = self.primero
        contador = 0

        while contador < i - 1:

            nodo_anterior = nodo_anterior.siguiente
            contador += 1

        return self.insertar_despues(nodo_anterior, dato)


    def eliminar(self, nodo):

        if nodo is None:

            return print("El nodo no es válido")

        if nodo.anterior is None:

            self.primero = nodo.siguiente

        else:

            nodo.anterior.siguiente = nodo.siguiente

        if nodo.siguiente is None:

            self.ultimo = nodo.anterior

        else:

            nodo.siguiente.anterior = nodo.anterior

        nodo.anterior = None
        nodo.siguiente = None
        self.tamano -= 1


    def buscar(self, id):

        nodo_actual = self.primero

        while nodo_actual is not None:

            if nodo_actual.dato.id == id:

                return nodo_actual

            nodo_actual = nodo_actual.siguiente

        return None


    def indice(self, nodo):

        if nodo is None:

            return print("El nodo no es válido")

        contador = 0
        nodo_actual = self.primero

        while nodo_actual is not None:

            if nodo_actual == nodo:

                return contador

            nodo_actual = nodo_actual.siguiente
            contador += 1

        return print("El nodo no está en la lista")


