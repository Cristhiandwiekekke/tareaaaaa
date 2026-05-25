import random


def enc_max_min_recursivo(lista, indice=0):
    if indice == len(lista) - 1:
        return lista[indice], lista[indice]
    max_resto, min_resto = enc_max_min_recursivo(lista, indice + 1)
    
    if lista[indice] > max_resto:
        max_actual = lista[indice]
    else:
        max_actual = max_resto
        
    if lista[indice] < min_resto:
        min_actual = lista[indice]
    else:
        min_actual = min_resto
        
    return max_actual, min_actual

tamano = int(input("Indique el tamaño del arreglo: "))
arreglo = [random.randint(0, 100) for _ in range(tamano)]
print(f"\nArreglo generado: {arreglo}")

multiplos_de_3 = [num for num in arreglo if num % 3 == 0]
print(f"Múltiplos de 3 encontrados: {multiplos_de_3}")

if len(multiplos_de_3) == 0:
    print("No se encontraron múltiplos de 3 en el arreglo. No se puede calcular el promedio.")
else:
    maximo, minimo = enc_max_min_recursivo(multiplos_de_3)
    promedio = (maximo + minimo) / 2
    
    print(f"\nValor máximo múltiplo de 3: {maximo}")
    print(f"Valor mínimo múltiplo de 3: {minimo}")
    print(f"Resultado (Promedio): ({maximo} + {minimo}) / 2 = {promedio}") 