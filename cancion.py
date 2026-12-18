class Cancion:

    def __init__(self, id, titulo, artista, duracion):

        if type(id) != str or type(titulo) != str or type(artista) != str:

            return print("id, titulo y artista deben ser texto")

        if type(duracion) != int:

            return print("La duracion debe ser un entero")

        if duracion < 0:

            return print("La duracion no puede ser negativa")

        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

