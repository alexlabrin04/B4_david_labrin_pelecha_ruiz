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
    # Los nombres de los archivos se pasan al ejecutar el programa
    if len(sys.argv) != 3:
        print("Uso: python main.py catalogo.csv comandos.txt")
        return

    # Para que las tildes salgan bien también en Windows
    sys.stdout.reconfigure(encoding="utf-8")

    try:
        reproductor = Reproductor(cargar_catalogo(sys.argv[1]))

        with open(sys.argv[2], encoding="utf-8-sig") as f:
            lineas = f.read().splitlines()

    except (OSError, UnicodeDecodeError, csv.Error) as error:
        print(f"Error al leer el archivo: {error}")
        return

    for linea in lineas:
        linea = linea.strip()

        if not linea:
            continue

        print(f"> {linea}")

        try:
            reproductor.ejecutar(linea)
        except Exception:
            print("Error: comando no válido")

if __name__ == "__main__":
    main()
