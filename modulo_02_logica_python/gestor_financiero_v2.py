# Función que solicita un número positivo y protege contra errores de texto (ValueError)
def pedir_numero_positivo(mensaje):
    # Iniciamos un bucle infinito que solo se romperá cuando retorne un valor válido
    while True:
        try:
            # Validamos que el número sea estrictamente mayor a cero
            valor = float(input(mensaje))
            if valor <= 0:
                print("Error: El valor debe ser mayor a cero.")
            else:
                # Si es válido y positivo, retornamos el valor y salimos de la función
                return valor
        except ValueError:
            # Si float() falla porque el usuario escribió letras, capturamos el error aquí
            print("Error de formato: Por favor ingrese únicamente números válidos.")


# Funcion para calcular el balance financiero
def calcular_balance(ingresos, gastos):
    return ingresos - gastos


# Función para calcular el porcentaje de ahorro
def evaluar_salud_financiera(ingresos, ahorro):
    if ahorro < 0:
        return f"DEFICIT: Tus gastos superan tus ingresos en {abs(ahorro)}. Debes reducir tus gastos o aumentar tus ingresos."

    porcentaje_ahorro = (ahorro / ingresos) * 100

    if porcentaje_ahorro < 10:
        return f"AHORRO BAJO: Tu porcentaje de ahorro es del {porcentaje_ahorro:.2f}%. Debes reducir tus gastos variables."
    elif porcentaje_ahorro < 20:
        return f"FINANZAS ESTABLES: Tu porcentaje de ahorro es del {porcentaje_ahorro:.2f}%. Mantén tus hábitos financieros."
    else:
        return f"SALUD FINANCIERA OPTIMA: Tu porcentaje de ahorro es del {porcentaje_ahorro:.2f}%. ¡Excelente trabajo!"


print("=== Gestor Financiero Modular===")
nombre = input("Ingrese su nombre: ")

# 1. Llamamos 3 veces a la función de pedir_numero_positivo para obtener ingresos, gastos fijos y gastos variables
ingresos = pedir_numero_positivo("Digite sus ingresos mensuales: ")
gastos_fijos = pedir_numero_positivo("Digite sus gastos fijos mensuales: ")
gastos_variables = pedir_numero_positivo("Digite sus gastos variables mensuales: ")

# 2. Calculamos el balance financiero usando las otras funciones
total_gastos = gastos_fijos + gastos_variables
ahorro_neto = calcular_balance(ingresos, total_gastos)
diagnostico = evaluar_salud_financiera(ingresos, ahorro_neto)

# 3. Mostramos los resultados al usuario
print(f"\n=== Resumen Financiero de {nombre} ===")
print(f"Total de gastos: ${total_gastos:,.2f}")
print(f"Ahorro neto: ${ahorro_neto:,.2f}")
print(f"Diagnóstico: {diagnostico}")
