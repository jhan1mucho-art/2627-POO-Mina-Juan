# Programa principal: crea mascotas y ejecuta sus métodos.
from mascota import Mascota


# Cada objeto contiene sus propios atributos.
mascota1 = Mascota("Max", "perro", 3)
mascota2 = Mascota("Luna", "gato", 2)

# Se muestran los datos y el sonido de cada mascota.
for mascota in (mascota1, mascota2):
    mascota.mostrar_informacion()
    mascota.hacer_sonido()
