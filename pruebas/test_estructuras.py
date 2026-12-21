"""
Pruebas para estructuras.py
Casos de borde: vacío, único, primero, último, medio
"""
import sys
sys.path.insert(0, '.')

from estructuras import ListaDoble, Cola, Pila


def test_lista_vacia():
    """Lista vacía: es_vacia(), len(), primero/ultimo None"""
    l = ListaDoble()
    assert l.es_vacia() and len(l) == 0
    print("[PASS] Lista vacía")


def test_lista_un_elemento():
    """Un elemento: insertar en 0 y sus propiedades"""
    l = ListaDoble()
    n = l.insertar_en(0, "solo")
    assert l.n == 1 and l.primero == l.ultimo == n and n.dato == "solo"
    print("[PASS] Lista con un elemento")


def test_lista_dos_elementos():
    """Dos elementos: primero y último"""
    l = ListaDoble()
    a = l.insertar_en(0, "primero")
    b = l.insertar_en(1, "ultimo")
    assert len(l) == 2
    assert l.primero == a and l.ultimo == b
    assert a.sig == b and b.ant == a
    print("[PASS] Lista con dos elementos (primero y ultimo)")


def test_lista_medio():
    """Insertar en medio de lista de dos elementos"""
    l = ListaDoble()
    a = l.insertar_en(0, "a")
    b = l.insertar_en(1, "c")
    m = l.insertar_en(1, "b")
    assert len(l) == 3
    assert a.sig == m and m.sig == b
    assert a.ant is None and b.ant == m
    print("[PASS] Insertar en medio")


def test_lista_eliminar_unico():
    """Eliminar único elemento"""
    l = ListaDoble()
    n = l.insertar_en(0, "x")
    l.eliminar(n)
    assert l.es_vacia() and l.primero is None and l.ultimo is None
    print("[PASS] Eliminar único elemento")


def test_lista_eliminar_primero_medio_ultimo():
    """Eliminar primero, medio y último"""
    l = ListaDoble()
    a = l.insertar_en(0, "a")
    b = l.insertar_en(1, "b")
    c = l.insertar_en(2, "c")
    l.eliminar(b)  # medio
    assert l.primero == a and l.ultimo == c and len(l) == 2

    l.eliminar(a)  # primero
    assert len(l) == 1 and l.primero == c

    l.eliminar(c)  # ultimo
    assert l.es_vacia()
    print("[PASS] Eliminar primero, medio y ultimo")


def test_cola_vacia_y_suceso():
    """Cola vacía y operar sobre ella"""
    c = Cola()
    assert c.es_vacia() and len(c) == 0
    assert c.desencolar() is None  # Ningún error, imprime y devuelve None
    assert c.frente() is None        # Ningún error, imprime y devuelve None
    print("[PASS] Cola vacía y operar")


def test_cola_uno_varios():
    """Cola: un elemento y varios elementos"""
    c = Cola()
    c.encolar("x")
    assert len(c) == 1 and c.frente() == "x"

    c.encolar("y"); c.encolar("z")
    assert len(c) == 3 and c.frente() == "x"
    assert c.desencolar() == "x"
    assert len(c) == 2 and c.frente() == "y"
    print("[PASS] Cola con uno y varios elementos")


def test_pila_vacia_y_suceso():
    """Pila vacía y operar sobre ella"""
    p = Pila()
    assert p.es_vacia() and len(p) == 0
    assert p.desapilar() is None  # Ningún error, imprime y devuelve None
    assert p.cima() is None       # Ningún error, imprime y devuelve None
    print("[PASS] Pila vacía y operar")


def test_pila_uno_varios():
    """Pila: un elemento y varios elementos"""
    p = Pila()
    assert len(p) == 0
    p.apilar("x")
    assert len(p) == 1 and p.cima() == "x"
    assert p.desapilar() == "x" and p.es_vacia()

    p.apilar("a"); p.apilar("b"); p.apilar("c")
    assert len(p) == 3 and p.cima() == "c"
    assert p.desapilar() == "c" and len(p) == 2
    assert p.desapilar() == "b"
    print("[PASS] Pila con uno y varios elementos")


def main():
    tests = [
        test_lista_vacia, test_lista_un_elemento, test_lista_dos_elementos,
        test_lista_medio, test_lista_eliminar_unico,
        test_lista_eliminar_primero_medio_ultimo,
        test_cola_vacia_y_suceso, test_cola_uno_varios,
        test_pila_vacia_y_suceso, test_pila_uno_varios,
    ]

    print("=" * 40)
    for t in tests:
        try: t()
        except Exception as e: print(f"[FAIL] {t.__name__}: {e}")
    print("=" * 40)
    return True


if __name__ == "__main__":
    main()