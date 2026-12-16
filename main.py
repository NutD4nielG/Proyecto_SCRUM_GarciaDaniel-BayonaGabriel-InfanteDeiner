"""
MotoRápido - Incremento Sprint 1
Developer principal: Gabriel

Funcionalidades integradas:
1. Registrar cliente y motocicleta.
2. Abrir orden de servicio con el problema reportado.
3. Buscar una motocicleta por placa y consultar el estado de su orden.

Los datos se guardan localmente en datos.json para trabajar sin internet
y conservar la información al cerrar el programa.
"""

import json
import re
from pathlib import Path

RUTA_JSON = Path(__file__).with_name("datos.json")
ESTADOS = ("recibida", "diagnóstico", "en reparación", "lista", "entregada")


def datos_vacios():
    return {"clientes": [], "motocicletas": [], "ordenes": []}


def leer_datos():
    """Lee el archivo JSON o crea uno nuevo si todavía no existe."""
    if not RUTA_JSON.exists():
        datos = datos_vacios()
        guardar_datos(datos)
        return datos

    try:
        with RUTA_JSON.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        for clave in ("clientes", "motocicletas", "ordenes"):
            if clave not in datos or not isinstance(datos[clave], list):
                datos[clave] = []
        return datos

    except (OSError, json.JSONDecodeError):
        print("No fue posible leer datos.json. Se iniciará una estructura vacía.")
        return datos_vacios()


def guardar_datos(datos):
    """Guarda toda la información en el archivo JSON."""
    try:
        with RUTA_JSON.open("w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)
        return True
    except OSError:
        print("Error: no se pudo guardar la información.")
        return False


def pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo es obligatorio. Intente nuevamente.")


def pedir_placa():
    """Formato solicitado en la entrevista: tres letras, dos números y una letra."""
    while True:
        placa = pedir_texto("Placa (ejemplo ABC12D): ").upper()
        if re.fullmatch(r"[A-Z]{3}[0-9]{2}[A-Z]", placa):
            return placa
        print("Placa inválida. Use tres letras, dos números y una letra. Ejemplo: ABC12D.")


def pedir_kilometraje():
    while True:
        try:
            km = int(pedir_texto("Kilometraje de ingreso: "))
            if km >= 0:
                return km
            print("El kilometraje no puede ser negativo.")
        except ValueError:
            print("Ingrese el kilometraje como número entero.")


def buscar_cliente(datos, cedula):
    return next((c for c in datos["clientes"] if c["cedula"] == cedula), None)


def buscar_moto(datos, placa):
    return next((m for m in datos["motocicletas"] if m["placa"] == placa), None)


def registrar_cliente_y_moto(datos):
    print("\n--- REGISTRAR CLIENTE Y MOTOCICLETA ---")
    placa = pedir_placa()

    if buscar_moto(datos, placa):
        print("No se puede registrar: ya existe una motocicleta con esa placa.")
        return

    cedula = pedir_texto("Cédula del cliente: ")
    cliente = buscar_cliente(datos, cedula)

    if cliente is None:
        cliente = {
            "nombre": pedir_texto("Nombre del cliente: "),
            "cedula": cedula,
            "celular": pedir_texto("Celular del cliente: ")
        }
        datos["clientes"].append(cliente)
    else:
        print("Cliente encontrado:", cliente["nombre"])

    moto = {
        "placa": placa,
        "marca": pedir_texto("Marca de la moto: "),
        "modelo": pedir_texto("Modelo de la moto: "),
        "kilometraje": pedir_kilometraje(),
        "cedula_cliente": cedula
    }
    datos["motocicletas"].append(moto)

    if guardar_datos(datos):
        print("Cliente y motocicleta registrados correctamente.")


def abrir_orden(datos):
    print("\n--- ABRIR ORDEN DE SERVICIO ---")
    placa = pedir_placa()
    moto = buscar_moto(datos, placa)

    if moto is None:
        print("No existe una motocicleta con esa placa. Regístrela primero.")
        return

    problema = pedir_texto("Describa el problema que presenta la moto: ")

    numero = max((o["numero"] for o in datos["ordenes"]), default=0) + 1
    orden = {
        "numero": numero,
        "placa": placa,
        "problema": problema,
        "estado": "recibida"
    }
    datos["ordenes"].append(orden)

    if guardar_datos(datos):
        print(f"Orden {numero} abierta correctamente. Estado: recibida.")


def consultar_estado(datos):
    print("\n--- CONSULTAR ESTADO POR PLACA ---")
    placa = pedir_placa()
    moto = buscar_moto(datos, placa)

    if moto is None:
        print("No se encontró una motocicleta con esa placa.")
        return

    ordenes = [o for o in datos["ordenes"] if o["placa"] == placa]
    print(f"Moto: {moto['marca']} {moto['modelo']}")
    print(f"Placa: {moto['placa']}")

    if not ordenes:
        print("La motocicleta está registrada, pero todavía no tiene una orden.")
        return

    orden = ordenes[-1]
    print(f"Número de orden: {orden['numero']}")
    print(f"Problema reportado: {orden['problema']}")
    print(f"Estado actual: {orden['estado']}")


def mostrar_menu():
    print("\n========== MOTORÁPIDO ==========")
    print("1. Registrar cliente y motocicleta")
    print("2. Abrir orden de servicio")
    print("3. Buscar estado por placa")
    print("0. Guardar y salir")
    print("================================")


def main():
    datos = leer_datos()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_cliente_y_moto(datos)
        elif opcion == "2":
            abrir_orden(datos)
        elif opcion == "3":
            consultar_estado(datos)
        elif opcion == "0":
            if guardar_datos(datos):
                print("Información guardada. Hasta pronto.")
            break
        else:
            print("Opción no válida. Seleccione 1, 2, 3 o 0.")


if __name__ == "__main__":
    main()
