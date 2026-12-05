# =========================================================
# Nombre del estudiante: [Mildred Angelica Bautista Caceres]
# Grupo: [213022_397]
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# =========================================================

# -----------------------------------------------------------------------------
# Problema 3: Control de inventario y reabastecimiento
# Entrada: Matriz con filas [Código, Nombre, Stock actual, Stock mínimo].
# Regla:
#   - Si stock_actual < stock_minimo -> pedir (stock_minimo - stock_actual)
#   - Si stock_actual >= stock_minimo -> pedir 0
# Salida: Lista con el nombre de cada artículo y la cantidad a solicitar.
# -----------------------------------------------------------------------------


# Función que calcula la cantidad de artículos que se deben solicitar
def calcular_pedido(stock_actual, stock_minimo):

    # Verifica si el stock actual es menor que el stock mínimo requerido
    if stock_actual < stock_minimo:

        # Calcula la cantidad necesaria para alcanzar el stock mínimo
        return stock_minimo - stock_actual

    else:
        # Si hay suficiente stock, no es necesario realizar pedido
        return 0


# Matriz que almacena la información del inventario
# Formato: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 15],
    ["A003", "Monitor", 4, 10],
    ["A004", "Impresora", 3, 5],
    ["A005", "Memoria USB", 25, 20]
]

# Muestra el título del reporte
print("\nLISTA DE REABASTECIMIENTO")

# Imprime una línea decorativa para mejorar la presentación
print("=" * 50)

# Recorre cada artículo almacenado en la matriz
for articulo in inventario:

    # Obtiene el código del artículo
    codigo = articulo[0]

    # Obtiene el nombre del artículo
    nombre = articulo[1]

    # Obtiene el stock actual del artículo
    stock_actual = articulo[2]

    # Obtiene el stock mínimo requerido
    stock_minimo = articulo[3]

    # Llama a la función para calcular la cantidad que debe solicitarse
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Muestra el nombre del artículo
    print(f"Artículo: {nombre}")

    # Muestra la cantidad exacta que debe solicitarse
    print(f"Cantidad a solicitar: {cantidad_pedir}")

    # Imprime una línea separadora entre registros
    print("-" * 50)
