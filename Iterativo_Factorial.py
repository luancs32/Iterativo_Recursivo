def fact_iterativo(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

# --- Bloque principal ---

# 1. Pedimos el número y lo convertimos a entero (int)
numero = int(input("Ingresa un número para calcular su factorial: "))

# 2. Validamos que no sea negativo (opcional, pero recomendado)
if numero < 0:
    print("No existe el factorial de números negativos.")
else:
    # 3. Llamamos a la función e imprimimos
    print(f"Resultado (Iterativo): El factorial de {numero} es {fact_iterativo(numero)}")