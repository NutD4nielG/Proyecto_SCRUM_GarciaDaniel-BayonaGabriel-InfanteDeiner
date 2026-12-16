# MotoRápido — Trabajo de Gabriel (Developer)

## Responsabilidades desarrolladas

### Lectura y escritura JSON
El programa utiliza `datos.json` para guardar clientes, motocicletas y órdenes. Lee el archivo al iniciar y guarda los cambios después de cada registro. El archivo está en el mismo directorio que `main.py`, por lo que no necesita internet ni una base de datos externa.

### Registrar clientes y motos
Solicita los datos que Don Hernán indicó en la entrevista:
- Cliente: nombre, cédula y celular.
- Motocicleta: placa, marca, modelo y kilometraje de ingreso.

Si la cédula ya existe, reutiliza el cliente registrado para asociarle otra motocicleta.

### Validar placas y evitar duplicados
La placa debe tener tres letras, dos números y una letra, por ejemplo `ABC12D`. El programa convierte las letras a mayúsculas y no permite registrar una motocicleta con una placa que ya exista.

### Integrar los tres desarrollos
El menú principal conecta las tres funcionalidades del Sprint 1:
1. Registrar cliente y motocicleta.
2. Abrir una orden con la descripción del problema y estado inicial `recibida`.
3. Consultar por placa la información de la moto y el estado de su orden.

En el trabajo en equipo, las funciones de apertura de orden y consulta deben revisarse con las versiones entregadas por sus responsables antes de realizar el commit final de integración.

### Probar el funcionamiento general
Casos de prueba recomendados:
- Registrar una placa válida como `ABC12D`.
- Intentar registrar otra moto con la misma placa.
- Ingresar una placa con formato incorrecto.
- Abrir una orden para una moto registrada e incluir el problema reportado.
- Consultar una placa con orden y comprobar que se muestre el estado.
- Consultar una placa inexistente.
- Cerrar y volver a ejecutar el programa para comprobar que los datos continúan guardados.

Registrar en el README del equipo los resultados reales de las pruebas; no marcar una prueba como aprobada sin ejecutarla.

## Cómo ejecutar el programa
1. Instalar Python 3.
2. Descargar o clonar el repositorio del proyecto.
3. Abrir una terminal en la carpeta que contiene `main.py`.
4. Ejecutar:

```bash
python main.py
```

5. Usar las opciones del menú.
6. Elegir `0` para guardar y salir.

No se requiere instalar librerías externas. El módulo `json`, `re` y `pathlib` pertenecen a la biblioteca estándar de Python.

## Evidencia de trabajo de Gabriel
Subir los cambios al repositorio desde la cuenta propia de GitHub mediante commits. Los commits deben reflejar el trabajo realizado; no se deben inventar fechas ni evidencias.
