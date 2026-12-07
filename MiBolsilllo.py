ARCHIVO = "gastos.txt"
gastos = []  #cada gasto se realizara con lista por ej:descripcion una categoria y un valor 


def pedir_texto(mensaje):
    """Pide un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip().replace(";", ",")
        if texto:
            return texto
        print("Este campo no puede estar vacío.")


# falta guardar hacer validacion etc 
# solo se hizo estructura base e inicial