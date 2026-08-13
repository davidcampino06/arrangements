
lista_1d = [0, 0, 0, 0, 0]

lista_2d = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]


lista_1d.insert(2, "Estructura de datos")
print("Lista después de insertar:", lista_1d)


lista_2d[2][2] = None
print("Matriz después de eliminar fila3-columna3:")
print(lista_2d[0])
print(lista_2d[1])
print(lista_2d[2])