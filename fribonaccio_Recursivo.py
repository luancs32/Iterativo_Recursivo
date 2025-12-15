
def fibonacci_recursivo(n):
   
    # Validación
    if n < 0:
        return "Error: Debe ser un entero positivo."
    # Caso base
    # Sin esto, la función se llamaría infinitamente.
    if n <= 1:
        return n

    # La función se llama a sí misma dos veces para sumar los anteriores.
    else:
        return fibonacci_recursivo(n - 1) + fibonacci_recursivo(n - 2)

# PRUEBA DEL CÓDIGO
if __name__ == "__main__":
    n = int(input("Recursivo - Ingresa la posición: "))
    
    # Advertencia si el número es alto
    if n > 35:
        print("Calculando... (Pacencia, el método recursivo es lento en números altos)")
        
    resultado = fibonacci_recursivo(n)
    print(f"El valor en la posición {n} es: {resultado}")