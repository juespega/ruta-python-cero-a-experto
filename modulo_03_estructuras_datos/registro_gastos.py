"""Función de captura blindada (pedir_monto()): Usa while True y try / except ValueError para pedir montos válidos (> 0). (Si el usuario escribe 0 para indicar que ya no quiere registrar más gastos, la función puede retornar 0 para detener la carga)."""


def pedir_monto(mensaje):
    while True:
        try:
            monto = float(input(mensaje))
            if monto < 0:
                print("Error: El monto debe ser un número positivo.")
            else:
                return monto
        except ValueError:
            print("Error de formato: Por favor ingrese únicamente números válidos.")


print("=== Registro Dinámico de Gastos ===")

# Constante en tupla para las categorías de gastos, lo que permite una fácil modificación y mantenimiento del código.
CATEGORIAS = ("Hogar", "Alimentación", "Transporte", "Entretenimiento")
# Se debe mostrar al inicio como referencia para que el usuario sepa qué categorías están disponibles.
print("Categorías disponibles:")
for categoria in CATEGORIAS:
    print(f"- {categoria}")

# Lista vacía donde iremos acumulando los gastos válidos
historial_gastos = []

""" Usa un ciclo while True: que pida cada gasto; si el usuario ingresa 0, usa break para salir del ciclo; de lo contrario, agrega el monto a la lista con historial_gastos.append(monto). """
# Ciclo de carga dinámica de gastos
while True:
    # Llamamos a nuestra función que permite positivos o 0
    monto = pedir_monto("Ingrese el monto del gasto (o 0 para finalizar): ")
    # Si el usuario ingresó 0 (incluso en el primer registro), salimos de inmediato
    if monto == 0:
        break
    # Si no fue 0, sabemos con seguridad que es > 0 y lo agregamos a la lista
    historial_gastos.append(monto)

""" #Análisis estadístico (Si la lista no está vacía, if len(historial_gastos) > 0:): recorre la lista con enumerate(historial_gastos, start=1) para listar cada gasto numerado.  Calcula e imprime: Cantidad de gastos registrados (len()), Total gastado (sum()), Promedio por gasto (total / cantidad), Gasto más alto(max()) y hasto más bajo(min()). """

# Al salir del ciclo, verificamos si la lista quedó vacía (por si puso 0 al inicio)
if len(historial_gastos) == 0:
    print("\nNo se registraron gastos en esta sesión")
else:
    print("\n=== Análisis de Gastos Registrados ===")
    for i, gasto in enumerate(historial_gastos, start=1):
        print(f"Gasto {i}: ${gasto:.2f}")

    cantidad_gastos = len(historial_gastos)
    total_gastado = sum(historial_gastos)
    promedio_gasto = total_gastado / cantidad_gastos
    gasto_mas_alto = max(historial_gastos)
    gasto_mas_bajo = min(historial_gastos)

    print(f"\nCantidad de gastos registrados: {cantidad_gastos}")
    print(f"Total gastado: ${total_gastado:.2f}")
    print(f"Promedio por gasto: ${promedio_gasto:.2f}")
    print(f"Gasto más alto: ${gasto_mas_alto:.2f}")
    print(f"Gasto más bajo: ${gasto_mas_bajo:.2f}")
