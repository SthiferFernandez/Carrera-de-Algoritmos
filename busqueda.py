# Busqueda secuencial en el arreglo
def busqueda_secuencial(arr, objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
    return -1


# Busqueda binaria en arreglo ordenado
def busqueda_binaria(arr_ordenado, objetivo):
    izq = 0
    der = len(arr_ordenado) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if arr_ordenado[medio] == objetivo:
            return medio
        elif arr_ordenado[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    return -1
