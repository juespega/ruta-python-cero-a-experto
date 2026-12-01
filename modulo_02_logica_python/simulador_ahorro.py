print("Simulador de Ahorro")

# Solicitar al usuario que ingrese los meses a proyectar
meses_a_proyectar = int(input("Ingrese la cantidad de meses a proyectar: "))

# Validación de meses a proyectar
while meses_a_proyectar <= 0:
    print("Error: La cantidad de meses a proyectar debe ser mayor a cero.")
    meses_a_proyectar = int(input("Ingrese la cantidad de meses a proyectar: "))

# Solicitar ahorro mensual estimado y la meta total de ahorro
ahorro_mensual_estimado = float(input("Ingrese su ahorro mensual estimado: "))
while ahorro_mensual_estimado <= 0:
    print("Error: El ahorro mensual estimado debe ser un valor positivo.")
    ahorro_mensual_estimado = float(input("Ingrese su ahorro mensual estimado: "))

meta_total_ahorro = float(input("Ingrese su meta total de ahorro: "))
while meta_total_ahorro <= 0:
    print("Error: La meta total de ahorro debe ser un valor positivo.")
    meta_total_ahorro = float(input("Ingrese su meta total de ahorro: "))

# Calcular el ahorro total proyectado
ahorro_acumulado = 0
for mes in range(1, meses_a_proyectar + 1):
    ahorro_acumulado += ahorro_mensual_estimado
    print(f"Mes {mes}: Ahorro acumulado: ${ahorro_acumulado:,.2f}")

# Verificar si se alcanzó la meta de ahorro
if ahorro_acumulado >= meta_total_ahorro:
    print(
        f"¡Felicidades! Has alcanzado tu meta de ahorro de ${meta_total_ahorro:,.2f}."
    )
else:
    print(
        f"No has alcanzado tu meta de ahorro. Ahorro acumulado: ${ahorro_acumulado:,.2f}. Meta: ${meta_total_ahorro:,.2f}."
    )
