'''
No es nada raro, literalmente es la implementación de 
ListaEnlazada (Cambiando el nombre por ListaDoble por el enunciado)
Y las clases Pila y Cola, hechas en clase
'''

# Implementación de ListaDoble (adaptación de ListaEnlazada) y estructuras Pila y Cola.


class Nodo:
    def __init__(self, dato):
        # Guarda el valor/objeto y los enlaces a nodos adyacentes
        self.dato = dato
        self.ant = None
        self.sig = None


class ListaDoble:
    def __init__(self):
        # Extremos de la lista y número de elementos
        self.primero = None
        self.ultimo = None
        self.n = 0

    def es_vacia(self):
        # Indica si no hay elementos
        return self.n == 0

    def __len__(self):
        # Permite usar len(lista)
        return self.n

    def insertar_final(self, dato):
        # Crea e inserta un nodo al final; devuelve el nodo creado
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
            # Si era el último, actualizamos la cola
            self.ultimo = nuevo

        nodo.sig = nuevo
        self.n += 1
        return nuevo

    def insertar_en(self, i, dato):
        # Inserta en la posición `i` (0 = inicio, n = final)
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

        # Avanza hasta el nodo anterior a la posición deseada
        nodo_anterior = self.primero
        contador = 0
        while contador < i - 1:
            nodo_anterior = nodo_anterior.sig
            contador += 1

        return self.insertar_despues(nodo_anterior, dato)

    def eliminar(self, nodo):
        # Desenlaza y elimina `nodo` de la lista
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

        # Limpia referencias del nodo eliminado
        nodo.ant = None
        nodo.sig = None
        self.n -= 1

    def buscar(self, id):
        # Devuelve el primer nodo cuyo dato tenga `id` coincidente, o None
        nodo_actual = self.primero
        while nodo_actual is not None:
            if nodo_actual.dato.id == id:
                return nodo_actual
            nodo_actual = nodo_actual.sig
        return None

    def indice(self, nodo):
        # Devuelve el índice de `nodo` si pertenece a la lista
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
        # Suma recursiva de `dato.duracion` en toda la lista
        def suma(nodo):
            if nodo is None:
                return 0
            return nodo.dato.duracion + suma(nodo.sig)

        return suma(self.primero)

    def duracion_total_iter(self):
        # Suma iterativa de `dato.duracion`
        total = 0
        nodo_actual = self.primero
        while nodo_actual is not None:
            total += nodo_actual.dato.duracion
            nodo_actual = nodo_actual.sig
        return total

    def canciones_de(self, artista):
        # Devuelve una lista con los `id` de canciones del `artista`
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
        # Invierte los enlaces de todos los nodos y luego intercambia extremos
        def invertir_nodo(nodo):
            if nodo is None:
                return
            siguiente = nodo.sig
            nodo.sig, nodo.ant = nodo.ant, nodo.sig
            invertir_nodo(siguiente)

        invertir_nodo(self.primero)
        self.primero, self.ultimo = self.ultimo, self.primero

    def ordenar_insercion(self, clave):
        # Ordenación por inserción in-place usando la función `clave(nodo)`
        if self.primero is None or self.primero.sig is None:
            return

        ultimo_ordenado = self.primero
        actual = self.primero.sig

        while actual is not None:
            siguiente = actual.sig

            if not (clave(actual) < clave(ultimo_ordenado)):
                # Ya está en orden respecto al final de la parte ordenada
                ultimo_ordenado = actual
            else:
                # Extrae `actual` de su posición actual
                ultimo_ordenado.sig = siguiente
                if siguiente is not None:
                    siguiente.ant = ultimo_ordenado

                # Busca hacia atrás dónde insertar `actual`
                p = ultimo_ordenado
                while p is not None and clave(actual) < clave(p):
                    p = p.ant

                if p is None:
                    # Va al principio de la lista
                    actual.ant = None
                    actual.sig = self.primero
                    self.primero.ant = actual
                    self.primero = actual
                else:
                    # Va justo después de `p`
                    actual.ant = p
                    actual.sig = p.sig
                    p.sig.ant = actual
                    p.sig = actual

            actual = siguiente

        self.ultimo = ultimo_ordenado
    '''
    Nuevas implementaciones hechas por Ruiz
    '''

    def ordenar_merge(self, clave):
        # Encuentra el nodo previo a la mitad usando tortuga y liebre
        def mitad(cabeza):
            lento = cabeza
            rapido = cabeza.sig
            while rapido is not None and rapido.sig is not None:
                lento = lento.sig
                rapido = rapido.sig.sig
            return lento

        # Fusiona dos sublistas enlazadas ordenadas por `clave`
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

            # Conecta el resto de la sublista que no se haya agotado
            cola.sig = izq if izq is not None else der
            return cabeza

        # Divide recursivamente y mezcla
        def ordenar(cabeza):
            if cabeza is None or cabeza.sig is None:
                return cabeza

            medio = mitad(cabeza)
            segunda = medio.sig
            medio.sig = None  # Corta el enlace entre mitades

            return mezclar(ordenar(cabeza), ordenar(segunda))

        self.primero = ordenar(self.primero)

        # Reconstruye los punteros `ant` y actualiza `ultimo`
        anterior = None
        nodo = self.primero
        while nodo is not None:
            nodo.ant = anterior
            anterior = nodo
            nodo = nodo.sig

        self.ultimo = anterior

'''
Fin de las nuevas implementaciones; inicio de Pila y Cola
'''

class NodoSimple:
    def __init__(self, dato):
        # Nodo de enlace simple para pila y cola
        self.dato = dato
        self.sig = None


class Pila:
    def __init__(self):
        # Estructura LIFO (último en entrar, primero en salir)
        self.nodo_cima = None
        self.n = 0

    def apilar(self, x):
        # Inserta un elemento en la cima
        nuevo = NodoSimple(x)
        nuevo.sig = self.nodo_cima
        self.nodo_cima = nuevo
        self.n += 1

    def desapilar(self):
        # Extrae y devuelve el elemento de la cima
        if self.es_vacia():
            return print("Pila vacia. No se puede desapilar.")

        viejo = self.nodo_cima
        valor = viejo.dato
        self.nodo_cima = viejo.sig
        viejo.sig = None
        self.n -= 1
        return valor

    def cima(self):
        # Consulta el valor en la cima sin extraerlo
        if self.es_vacia():
            return print("Pila vacia. No hay cima.")
        return self.nodo_cima.dato

    def es_vacia(self):
        return self.n == 0

    def __len__(self):
        return self.n


class Cola:
    def __init__(self):
        # Estructura FIFO (primero en entrar, primero en salir)
        self.nodo_frente = None
        self.nodo_final = None
        self.n = 0

    def __len__(self):
        return self.n

    def encolar(self, x):
        # Inserta un elemento al final
        nuevo = NodoSimple(x)

        if self.nodo_final is None:
            self.nodo_frente = nuevo
            self.nodo_final = nuevo
        else:
            self.nodo_final.sig = nuevo
            self.nodo_final = nuevo

        self.n += 1

    def desencolar(self):
        # Extrae y devuelve el elemento del frente
        if self.es_vacia():
            return print("Cola vacia. No se puede desencolar.")

        viejo = self.nodo_frente
        valor = viejo.dato
        self.nodo_frente = viejo.sig

        if self.nodo_frente is None:
            self.nodo_final = None

        viejo.sig = None
        self.n -= 1
        return

    def frente(self):

        if self.es_vacia():

            return print("Cola vacia. No hay frente.")

        return self.nodo_frente.dato


    def es_vacia(self):

        return self.n == 0

