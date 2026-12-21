class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(
            f"Hola, soy {self.nombre}, una mascota de especie "
            f"{self.especie}, y tengo {self.edad} años."
        )

    def cumplir_anios(self):
        self.edad += 1
        print(f"{self.nombre} cumplió años y ahora tiene {self.edad}.")


mi_perro = Mascota("Max", "perro", 3)
mi_gato = Mascota("Luna", "gato", 2)

mi_perro.presentarse()
mi_perro.cumplir_anios()

mi_gato.presentarse()
mi_gato.cumplir_anios()
