def suma_recursiva(n):
    # Condición de salida (Caso Base)
    if n == 1:
        return 1
    
    # Segmento recursivo: se llama a sí misma restando 1
    return n + suma_recursiva(n - 1)

# Simulamos el Main
if __name__ == "__main__":
    # Imprimimos el resultado llamando a la función con el 5
    print(f"Suma Recursiva de 6: {suma_recursiva(6)}")
    
    # Pausa para que no se cierre la consola inmediatamente
    input()