# Estructura completa y documentada de manejo de excepciones en Python

´try:´ # 1. ZONA DE RIESGO: Código que podría generar un fallo en tiempo de ejecución
numero = float(input("Ingresa un divisor: "))
resultado = 100 / numero

´except ValueError:´ # 2. PLAN DE RESCATE A: Se ejecuta si el usuario ingresa texto en lugar de número
print("Error: Debes ingresar un valor numérico.")

´except ZeroDivisionError:´ # 3. PLAN DE RESCATE B: Se ejecuta si el usuario ingresa 0 como divisor
print("Error: No se puede dividir entre cero.")

´else:´ # 4. ÉXITO: Se ejecuta SOLO si el bloque 'try' terminó sin ningún error
print(f"Resultado exitoso: {resultado:.2f}")

´finally:´ # 5. CIERRE: Se ejecuta SIEMPRE, ocurra o no un error
print("Proceso finalizado.")

- Excepciones más frecuentes: ´ValueError´(dato con formato inválido), ´ZeroDivisionError´ (división por cero), ´TypeError´ (operación entre tipos incompatibles), ´FileNotFoundError´ (archivo inexistente), ´IndexError´ / KeyError (índice o clave fuera de rango).
