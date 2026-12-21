# Sistema de registro de mascotas usando programación tradicional.


def registrar_mascota():
    """Solicita los datos de una mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra los datos registrados de forma organizada."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")


# Programa principal: registra y luego muestra una mascota.
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)
