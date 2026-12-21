import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from estructuras import ListaDoble
from cancion import Cancion

def construir(datos):
    lista = ListaDoble()
    for d in datos:
        lista.insertar_final(Cancion(*d))
    return lista

def ids_adelante(lista):
    res, nodo = [], lista.primero
    while nodo is not None:
        res.append(nodo.dato.id)
        nodo = nodo.sig
    return res

def ids_atras(lista):
    res, nodo = [], lista.ultimo
    while nodo is not None:
        res.append(nodo.dato.id)
        nodo = nodo.ant
    return res

def comprobar_enlaces(lista):
    adelante, atras = ids_adelante(lista), ids_atras(lista)
    assert adelante == atras[::-1]
    assert len(adelante) == lista.n
    if lista.n == 0:
        assert lista.primero is None and lista.ultimo is None
    else:
        assert lista.primero.ant is None and lista.ultimo.sig is None

DATOS = [
    ("C1", "t1", "X", 200),
    ("C2", "t2", "Y", 100),
    ("C3", "t3", "X", 100),
    ("C4", "t4", "Y", 200),
    ("C5", "t5", "X", 100),
]
POR_ARTISTA  = lambda c: c.artista
POR_DURACION = lambda c: c.duracion
POR_TITULO   = lambda c: c.titulo

ALGORITMOS = {"INSERCION": ListaDoble.ordenar_insercion,
              "MERGE": ListaDoble.ordenar_merge}

def test_vacia_y_un_nodo():
    for ordenar in ALGORITMOS.values():
        l = ListaDoble()
        ordenar(l, POR_TITULO)
        comprobar_enlaces(l)
        l = construir(DATOS[:1])
        ordenar(l, POR_TITULO)
        assert ids_adelante(l) == ["C1"]
        comprobar_enlaces(l)

def test_estabilidad_por_artista():
    for ordenar in ALGORITMOS.values():
        l = construir(DATOS)
        ordenar(l, POR_ARTISTA)
        assert ids_adelante(l) == ["C1", "C3", "C5", "C2", "C4"]
        comprobar_enlaces(l)

def test_estabilidad_por_duracion():
    for ordenar in ALGORITMOS.values():
        l = construir(DATOS)
        ordenar(l, POR_DURACION)
        assert ids_adelante(l) == ["C2", "C3", "C5", "C1", "C4"]
        comprobar_enlaces(l)

def test_dos_ordenaciones_seguidas():
    for primero in ALGORITMOS.values():
        for segundo in ALGORITMOS.values():
            l = construir(DATOS)
            primero(l, POR_DURACION)
            segundo(l, POR_ARTISTA)
            assert ids_adelante(l) == ["C3", "C5", "C1", "C2", "C4"]
            comprobar_enlaces(l)

def test_ya_ordenada_e_inversa():
    for ordenar in ALGORITMOS.values():
        l = construir([("A", "a", "x", 1), ("B", "b", "x", 2), ("C", "c", "x", 3)])
        ordenar(l, POR_DURACION)
        assert ids_adelante(l) == ["A", "B", "C"]
        l = construir([("C", "c", "x", 3), ("B", "b", "x", 2), ("A", "a", "x", 1)])
        ordenar(l, POR_DURACION)
        assert ids_adelante(l) == ["A", "B", "C"]
        comprobar_enlaces(l)

def test_actual_sigue_en_la_misma_cancion():
    for ordenar in ALGORITMOS.values():
        l = construir(DATOS)
        actual = l.buscar("C4")
        ordenar(l, POR_DURACION)
        assert actual.dato.id == "C4"
        assert l.indice(actual) == 4

def test_unicode():
    datos = [("A", "Última", "x", 1), ("B", "Río", "x", 1), ("C", "Ciudad", "x", 1)]
    for ordenar in ALGORITMOS.values():
        l = construir(datos)
        ordenar(l, POR_TITULO)
        assert ids_adelante(l) == ["C", "B", "A"]

def test_invertir():
    l = construir(DATOS)
    actual = l.buscar("C3")
    l.invertir()
    assert ids_adelante(l) == ["C5", "C4", "C3", "C2", "C1"]
    assert actual.dato.id == "C3"
    comprobar_enlaces(l)
    l.invertir()
    assert ids_adelante(l) == ["C1", "C2", "C3", "C4", "C5"]
    comprobar_enlaces(l)

def test_invertir_vacia_y_un_nodo():
    l = ListaDoble()
    l.invertir()
    comprobar_enlaces(l)
    l = construir(DATOS[:1])
    l.invertir()
    assert ids_adelante(l) == ["C1"]
    comprobar_enlaces(l)

def test_d1_y_d2():
    l = construir(DATOS)
    assert l.duracion_total_rec() == l.duracion_total_iter() == 700
    assert l.canciones_de("X") == ["C1", "C3", "C5"]
    assert l.canciones_de("Z") == []
    assert ListaDoble().duracion_total_rec() == 0

def test_versiones_iterativas():
    l = construir(DATOS)
    assert l.canciones_de_iter("X") == ["C1", "C3", "C5"]
    assert l.canciones_de_iter("Z") == []
    actual = l.buscar("C3")
    l.invertir_iter()
    assert ids_adelante(l) == ["C5", "C4", "C3", "C2", "C1"]
    assert actual.dato.id == "C3"
    comprobar_enlaces(l)
    l.invertir_iter()
    assert ids_adelante(l) == ["C1", "C2", "C3", "C4", "C5"]
    comprobar_enlaces(l)
    vacia = ListaDoble()
    vacia.invertir_iter()
    comprobar_enlaces(vacia)

if __name__ == "__main__":
    for nombre, f in list(globals().items()):
        if nombre.startswith("test_"):
            f()
            print("OK", nombre)
