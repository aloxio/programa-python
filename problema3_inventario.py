# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022) - Grupo 717
# Fase 5 - Evaluación Final POA
# Problema 3: reabastecimiento de inventario
# Estudiante: Juan Manuel Delgado Avila


def calcular_pedido(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# Matriz: [código, nombre, stock actual, stock mínimo requerido]
inventario = [
    ["A001", "Resistencias", 40, 100],
    ["A002", "Capacitores", 80, 50],
    ["A003", "Protoboards", 5, 15],
    ["A004", "Cables jumper", 60, 60],
    ["A005", "Diodos LED", 25, 90]
]

print("INFORME DE REABASTECIMIENTO")
print("-" * 40)
print(f"{'Artículo':<20}{'Cantidad a pedir':>20}")
print("-" * 40)

# Recorre la matriz fila por fila
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"{nombre:<20}{cantidad_pedir:>20}")

print("-" * 40)
