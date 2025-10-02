import csv
from datetime import datetime
import unittest


def interpretar_fecha(fecha_str):
    formatos = ["%d/%m/%Y", "%d-%m-%Y"]
    for f in formatos:
        try:
            return datetime.strptime(fecha_str, f)
        except ValueError:
            continue
    raise ValueError("Formato de fecha no reconocido")

def leer_ventas(ruta):
    acumulado = {}

    try:
        with open(ruta, encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for entrada in lector:
                try:
                    nombre = entrada["Producto"]
                    unidades = int(entrada["Cantidad"])
                    precio = int(entrada["ValorUnitario"])
                    fecha = interpretar_fecha(entrada["Fecha"])
                except Exception as error:
                    print("Error en fila:", entrada, "-", error)
                    continue

                if nombre not in acumulado:
                    acumulado[nombre] = {
                        "fechas": [fecha],
                        "cantidad": unidades,
                        "total": unidades * precio
                    }
                else:
                    acumulado[nombre]["fechas"].append(fecha)
                    acumulado[nombre]["cantidad"] += unidades
                    acumulado[nombre]["total"] += unidades * precio

    except FileNotFoundError:
        print("Archivo no encontrado:", ruta)
    except PermissionError:
        print("Sin permisos para leer el archivo.")

    return acumulado

def mostrar_resultado(datos):
    for item, info in datos.items():
        fechas = info["fechas"]
        print("Producto:", item)
        print("Fecha más antigua:", min(fechas).strftime("%d/%m/%Y"))
        print("Fecha más reciente:", max(fechas).strftime("%d/%m/%Y"))
        print("Cantidad total:", info["cantidad"])
        print("Valor acumulado:", info["total"])

def guardar_csv(datos, salida):
    columnas = ["Producto", "Fecha Min", "Fecha Max", "Cantidad Total", "Valor Total"]
    with open(salida, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        for item, info in datos.items():
            fechas = info["fechas"]
            escritor.writerow({
                "Producto": item,
                "Fecha Min": min(fechas).strftime("%d/%m/%Y"),
                "Fecha Max": max(fechas).strftime("%d/%m/%Y"),
                "Cantidad Total": info["cantidad"],
                "Valor Total": info["total"]
            })

# ejecución
ventas = leer_ventas("ventas.csv")
if ventas:
    mostrar_resultado(ventas)
    guardar_csv(ventas, "ventas_salida.csv")

if __name__ == "__main__":
    # Parte funcional
    ventas = leer_ventas("ventas.csv")
    if ventas:
        mostrar_resultado(ventas)
        guardar_csv(ventas, "ventas_salida.csv")
    unittest.main()