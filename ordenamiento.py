import sys

# Ajuste de limite de recursion para arreglos grandes en quick sort
sys.setrecursionlimit(200000)


# Algoritmo de ordenamiento burbuja
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                intercambio = True
        if not intercambio:
            break
    return arr


# Algoritmo de ordenamiento por insercion
def insertion_sort(arr):
    for i in range(1, len(arr)):
        clave = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > clave:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = clave
    return arr


# Algoritmo de ordenamiento rapido (quick sort)
def quick_sort(arr):
    def _quick_sort(items, bajo, alto):
        while bajo < alto:
            pivote = items[(bajo + alto) // 2]
            i = bajo
            j = alto
            while i <= j:
                while items[i] < pivote:
                    i += 1
                while items[j] > pivote:
                    j -= 1
                if i <= j:
                    items[i], items[j] = items[j], items[i]
                    i += 1
                    j -= 1
            if (j - bajo) < (alto - i):
                if bajo < j:
                    _quick_sort(items, bajo, j)
                bajo = i
            else:
                if i < alto:
                    _quick_sort(items, i, alto)
                alto = j

    if len(arr) > 1:
        _quick_sort(arr, 0, len(arr) - 1)
    return arr
