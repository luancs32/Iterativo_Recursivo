def fact_recursivo(n):
    if n == 0:
        return 1
    return n * fact_recursivo(n - 1)

# --- Bloque principal ---

numero = int(input("Ingresa un número para calcular su factorial: "))

if numero < 0:
    print("Error: No puedes usar números negativos.")
else:
    # Llamamos a la función recursiva
    print(f"Resultado (Recursivo): El factorial de {numero} es {fact_recursivo(numero)}")