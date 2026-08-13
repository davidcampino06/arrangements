lista_1d = [0, 0, "Estructura de datos", 0, 0, 0]

lista_2d = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

if "Estructura de datos" in lista_1d:
    print("SI está en la lista unidimensional")
else:
    print("NO está en la lista unidimensional")

segunda_fila = lista_2d[1]
valor_buscado = 5

if valor_buscado in segunda_fila:
    indice = segunda_fila.index(valor_buscado)
    print("El valor", valor_buscado, "está en el índice:", indice)
else:
    print("El valor", valor_buscado, "no está en la segunda fila")