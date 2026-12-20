class Cancion:

    def __init__(self, id, titulo, artista, duracion):

        if type(id) != str or type(titulo) != str or type(artista) != str:

            return print("id, titulo y artista deben ser texto")

        if type(duracion) != int:

            return print("La duración debe ser un entero")

        if duracion < 0:

            return print("La duración no puede ser negativa")

        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

    def formato_duracion(self):

        horas = self.duracion // 3600
        minutos = (self.duracion % 3600) // 60
        segundos = self.duracion % 60

        if segundos < 10:

            segundos = "0" + str(segundos)

        if horas > 0:

            if minutos < 10:

                minutos = "0" + str(minutos)

            print(f"{horas}:{minutos}:{segundos}")

        else:

            print(f"{minutos}:{segundos}")

    def __str__(self):

        horas = self.duracion // 3600
        minutos = (self.duracion % 3600) // 60
        segundos = self.duracion % 60

        if segundos < 10:

            segundos = "0" + str(segundos)

        if horas > 0:

            if minutos < 10:

                minutos = "0" + str(minutos)

            tiempo = f"{horas}:{minutos}:{segundos}"

        else:

            tiempo = f"{minutos}:{segundos}"

        return print(f"{self.id} {self.titulo} - {self.artista} ({tiempo})")


