# Fribonacci_Iterativo.py
def fibonacci_iterativo(n):
    # Validación para negativos
    if n < 0:
        return "Error: Debe ser un entero positivo."
    
    # Casos base iniciales (0 y 1) se retornan directo
    if n <= 1:
        return n

    # Variables para almacenar los dos valores anteriores
    a, b = 0, 1
    
    # Ciclo desde el paso 2 hasta n
    for _ in range(2, n + 1):
        # Actualizamos a y b simultáneamente
        # a toma el valor de b
        # b toma el valor de la suma (a + b)
        a, b = b, a + b
    return b
# PRUEBA DEL CÓDIGO
if __name__ == "__main__":
    n = int(input("Iterativo - Ingresa la posición: "))
    resultado = fibonacci_iterativo(n)
    print(f"El valor en la posición {n} es: {resultado}")