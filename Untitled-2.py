"""
Juntos: w = write/escribir, r = read/leer, a = append/anadir.
1. Reemplazar 'Megan,38,desayuno' con su nombre, edad, y su preferencia.
2. Correr este código en su máquina local.
3. Verificar que salida.txt se crea con sus datos.
"""

# -----------------------------
# FUNCIONES PARA MANEJO DE ARCHIVOS
# -----------------------------

# w Función para escribir en el archivo
def escribirDocumento(data):
    with open("salida.txt", "w", encoding="utf-8") as fileToWriteTo:
        fileToWriteTo.write(data + "\n")


# TODO 1:
# Reemplazar con tus datos personales
miEntrada = "Kathy,25,almuerzo"  
escribirDocumento(miEntrada)


# TODO 2:
# Función para agregar datos de compañeros
def agregarAlDocumento(data):
    with open("salida.txt", "a", encoding="utf-8") as fileToWriteTo:
        fileToWriteTo.write(data + "\n")

# Agregar 3 líneas adicionales
agregarAlDocumento("Luis,30,desayuno")
agregarAlDocumento("Ana,22,cena")
agregarAlDocumento("Carlos,28,almuerzo")


# TODO 3:
# r - Leer y mostrar el contenido del archivo
def leerDocumento():
    with open("salida.txt", "r", encoding="utf-8") as fileToReadFrom:
        contenido = fileToReadFrom.read()
        print("Contenido de salida.txt:\n")
        print(contenido)

leerDocumento()


# -----------------------------
# TODO 4: Leer un archivo CSV e imprimir solo los cantantes
# Suponemos que tienes un archivo llamado 'capitulo13.csv'
# con datos como: nombre, tipo, país, etc.
# -----------------------------

import csv

def imprimir_cantantes():
    print("Cantantes encontrados en capitulo13.csv:\n")
    try:
        with open("capitulo13.csv", "r", encoding="utf-8") as archivo_csv:
            lector = csv.DictReader(archivo_csv)
            for fila in lector:
                if fila.get("tipo", "").lower() == "cantante":
                    print(fila.get("nombre"))
    except FileNotFoundError:
        print("ERROR: No se encontró el archivo capitulo13.csv")

# Llamada (solo imprime si el CSV existe)
imprimir_cantantes()


# -----------------------------
# TODO 5:
# Crear código para hacer algo más con el archivo CSV
# Ejemplo: Contar cuántas personas hay por país
# -----------------------------

def contar_por_pais():
    print("\nConteo de personas por país:\n")
    conteo = {}
    try:
        with open("capitulo13.csv", "r", encoding="utf-8") as archivo_csv:
            lector = csv.DictReader(archivo_csv)

            for fila in lector:
                pais = fila.get("pais", "Desconocido")
                conteo[pais] = conteo.get(pais, 0) + 1

        for pais, cantidad in conteo.items():
            print(f"{pais}: {cantidad} persona(s)")

    except FileNotFoundError:
        print("ERROR: No existe capitulo13.csv para procesar conteo.")

contar_por_pais()
