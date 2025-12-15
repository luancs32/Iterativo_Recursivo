def suma_iterativa(n):
    suma = 0
    # En Python, range es exclusivo en el límite superior, 
    # por eso usamos n + 1 para llegar hasta n.
    for i in range(1, n + 1):
        suma += i
    return suma

# Simulamos el Main
if __name__ == "__main__":
    # Imprimimos el resultado llamando a la función con el 5
    print(f"Suma Iterativa de 6: {suma_iterativa(6)}")
    
    # Equivalente a Console.ReadLine() para pausar la consola
    input()