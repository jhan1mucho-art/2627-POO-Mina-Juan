# Clase que representa una mascota y sus comportamientos.
class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos de esta mascota."""
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido asociado a la especie de la mascota."""
        sonidos = {
            "perro": "¡Guau!",
            "gato": "¡Miau!",
            "ave": "¡Pío!",
            "pájaro": "¡Pío!",
            "pajaro": "¡Pío!",
            "pez": "¡Glu, glu!",
        }
        sonido = sonidos.get(self.especie.casefold(), "hace un sonido")
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
