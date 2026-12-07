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
# se realiza la validacion de que el numero ingresado sea entero
# queda pendiente hacer lista de gastos registrados
