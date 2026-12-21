from algoritmos import ordenar_insercion_array
from cancion import Cancion
from reproductor import Reproductor


def cargar_catalogo(ruta):
    """Carga las canciones del archivo y las ordena por id."""
    catalogo = []

    with open(ruta, encoding="utf-8-sig") as f:
        # Saltamos la primera línea porque contiene la cabecera
        next(f, None)

        for linea in f:
            fila = linea.strip().split(";")

            # Comprobamos que la línea tenga todos los datos
            if len(fila) < 4:
                continue

            try:
                duracion = int(fila[3].strip())
            except ValueError:
                continue

            if duracion < 0:
                continue

            cancion = Cancion(
                fila[0].strip(),
                fila[1].strip(),
                fila[2].strip(),
                duracion
            )

            catalogo.append(cancion)

    # Ordenamos las canciones por id
    ordenar_insercion_array(catalogo)

    return catalogo


def main():
    # Pedimos los nombres de los archivos
    archivo_catalogo = input("Archivo del catálogo: ")
    archivo_comandos = input("Archivo de comandos: ")

    try:
        reproductor = Reproductor(cargar_catalogo(archivo_catalogo))

        with open(archivo_comandos, encoding="utf-8-sig") as f:
            lineas = f.read().splitlines()

    except OSError as error:
        print(f"Error al leer el archivo: {error}")
        return

    # Ejecutamos los comandos del archivo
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
