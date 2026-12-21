# Comparación entre Programación Tradicional y Programación Orientada a Objetos

## Estudiante

Mina Chala Juan Pablo

## Descripción

Este proyecto resuelve el mismo problema —registrar y mostrar los datos básicos de una mascota— utilizando dos enfoques:

- **Programación tradicional:** solicita por teclado el nombre, la especie y la edad, y usa funciones para registrar y mostrar la información.
- **Programación Orientada a Objetos (POO):** define la clase `Mascota`, que agrupa los atributos nombre, especie y edad con los métodos para mostrar la información y hacer un sonido. En `main.py` se crean dos mascotas.

## Estructura del proyecto

```text
programacion_tradicional/
└── tradicional.py

programacion_poo/
├── main.py
└── mascota.py
```

## Cómo ejecutar

Desde esta carpeta, ejecute uno de estos comandos:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

## Reflexión

En la programación tradicional, los datos se solicitan y se pasan entre funciones; esto funciona bien para una solución pequeña y directa. En POO, los atributos y comportamientos relacionados quedan agrupados en la clase `Mascota`, y cada objeto conserva sus propios datos. Esta organización facilita representar varias mascotas y ampliar el programa sin repetir la lógica para cada una.
