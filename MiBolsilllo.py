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

def ver_total():
    print("\n--- Total gastado ---")
    total = 0
    for gasto in gastos:
        total += gasto[2]
    print(f"Gastos registrados: {len(gastos)}")
    print(f"Total gastado: {formatear(total)}")

def guardar_gastos():
    """Guarda todos los gastos con el formato: Descripción; Categoría; Valor"""
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            for descripcion, categoria, valor in gastos:
                archivo.write(f"{descripcion}; {categoria}; {valor}\n")
    except OSError:
        print("No se pudo guardar el archivo gastos.txt.")


def cargar_gastos():
    """Lee gastos.txt. Si no existe o está vacío, empieza sin gastos."""
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                partes = linea.strip().split(";")
                if len(partes) != 3:
                    continue  
                valor = partes[2].strip()
                if valor.isascii() and valor.isdigit() and int(valor) > 0:
                    gastos.append([partes[0].strip(), partes[1].strip(), int(valor)])
    except FileNotFoundError:
        pass  
    except OSError:
        print("No se pudo leer el archivo gastos.txt.")



def registrar_gasto():
    print("\n--- Registrar gasto ---")
    descripcion = pedir_texto("Descripción: ")
    categoria = pedir_texto("Categoría (comida, transporte, servicios): ")
    valor = pedir_valor()
    gastos.append([descripcion, categoria, valor])
    guardar_gastos()
    print(f'Gasto "{descripcion}" registrado correctamente.')


def mostrar_menu():
    print("\n===== MIBOLSILLO =====")
    print("FONDO DE EMPLEADOS UNIDOS")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("======================")


def main():
    cargar_gastos()
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar_gasto()
        elif opcion == "2":
            listar_gastos()
        elif opcion == "3":
            ver_total()
        elif opcion == "4":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Seleccione un número del 1 al 4.")


if __name__ == "__main__":
    main()

# finalizado ya guarda y esta totalmente funcional ya almacena