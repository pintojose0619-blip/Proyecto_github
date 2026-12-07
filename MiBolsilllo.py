ARCHIVO = "gastos.txt"
gastos = []   


def pedir_texto(mensaje):
    """Pide un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip().replace(";", ",")
        if texto:
            return texto
        print("Este campo no puede estar vacío.")



def pedir_valor():
    """Pide un valor entero mayor que cero (en pesos)."""
    while True:
        entrada = input("Valor (en pesos): ").strip()
        if entrada.startswith("-") and entrada[1:].isdigit():
            print("No se permiten valores negativos.")
        elif not (entrada.isascii() and entrada.isdigit()):
            print("Valor no válido. Escribe solo números enteros, sin puntos, comas ni letras.")
        elif int(entrada) == 0:
            print("El valor debe ser mayor que cero.")
        else:
            return int(entrada)
        

def formatear(valor):
    """Muestra el valor con puntos de miles: 15000 -> $15.000"""
    return "$" + f"{valor:,}".replace(",", ".")


def listar_gastos():
    print("\n--- Lista de gastos ---")
    if not gastos:
        print("Aún no hay gastos registrados.")
        return
    for numero, gasto in enumerate(gastos, start=1):
        print(f"{numero}. {gasto[0]} | {gasto[1]} | {formatear(gasto[2])}")

# se realiza el listado de gastos registrados
# falta realizar el calculo del total gastado