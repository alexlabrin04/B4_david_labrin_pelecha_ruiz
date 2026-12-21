import csv
import sys

from algoritmos import ordenar_insercion_array
from cancion import Cancion
from reproductor import Reproductor

def cargar_catalogo(ruta):
    """Carga las canciones del CSV y las ordena por id."""
    catalogo = []

    with open(ruta, encoding="utf-8-sig", newline="") as f:
        # La cabecera nos dice si el separador es ; o ,
        cabecera = f.readline()
        separador = ";" if ";" in cabecera else ","

        for fila in csv.reader(f, delimiter=separador):
            # Comprobamos que la línea tenga todos los datos
            if len(fila) < 4:
                continue

            try:
                duracion = int(fila[3].strip())
            except ValueError:
                continue

            if duracion < 0:
                continue

            catalogo.append(Cancion(
                fila[0].strip(),
                fila[1].strip(),
                fila[2].strip(),
                duracion
            ))

    ordenar_insercion_array(catalogo)
    return catalogo


def main():
    while True:
        numero = input("\nComando a probar (01 al 15, 00 para salir): ")

        if numero == "00":
            print("Saliendo del programa...")
            break

        if not numero.isdigit() or int(numero) < 1 or int(numero) > 15:
            print("Número de comando inválido. Debe ser entre 01 y 15.")
            continue

        reproductor = Reproductor(cargar_catalogo("catalogo.csv"))
        archivo = open(f"pruebas/Comandos/comandos_{int(numero):02d}.txt", encoding="utf-8-sig")

        for linea in archivo:
            linea = linea.strip()

            if linea != "":
                print(f"> {linea}")
                reproductor.ejecutar(linea)

        archivo.close()


if __name__ == "__main__":
    main()
