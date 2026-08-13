# taller_gui.py
# Interfaz gráfica del taller de listas (unidimensional y bidimensional)

import tkinter as tk

ventana = tk.Tk()
ventana.title("Taller de Listas")
ventana.geometry("650x750")
ventana.configure(bg="#f2f2f2")

# ------------------------------------------------------
# Estas dos listas van a guardar lo que el usuario escriba
# ------------------------------------------------------
lista_1d = [0, 0, 0, 0, 0]

lista_2d = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]


# ======================================================
# SECCIÓN 1: Número de elementos: 5
# ======================================================

frame_seccion1 = tk.Frame(ventana, bg="#dbe9ff", bd=2, relief="groove")
frame_seccion1.pack(fill="x", padx=15, pady=(15, 10))

label_titulo = tk.Label(frame_seccion1, text="1. Número de elementos: 5",
                         font=("Arial", 13, "bold"), bg="#dbe9ff")
label_titulo.pack(pady=(10, 5))

# ---- fila de 5 casillas para el array unidimensional (color azul) ----
frame_1d = tk.Frame(frame_seccion1, bg="#dbe9ff")
frame_1d.pack(pady=5)

entradas_1d = []  # aquí guardamos las 5 casillas de texto

for i in range(5):
    caja = tk.Entry(frame_1d, width=6, justify="center", font=("Arial", 11),
                     bg="white", fg="#1a4d8f", relief="solid", bd=1)
    caja.grid(row=0, column=i, padx=5)
    entradas_1d.append(caja)

# ---- cuadrícula 3x3 para el array bidimensional (color verde, para diferenciarla) ----
label_2d = tk.Label(frame_seccion1, text="Array bidimensional (3x3):",
                     font=("Arial", 10, "italic"), bg="#dbe9ff")
label_2d.pack(pady=(15, 5))

frame_2d = tk.Frame(frame_seccion1, bg="#dbe9ff")
frame_2d.pack(pady=5)

entradas_2d = []  # aquí guardamos las 9 casillas (3 filas x 3 columnas)

for fila in range(3):
    fila_de_cajas = []
    for columna in range(3):
        caja = tk.Entry(frame_2d, width=6, justify="center", font=("Arial", 11),
                         bg="#eaffea", fg="#1a6b1a", relief="solid", bd=1)
        caja.grid(row=fila, column=columna, padx=5, pady=5)
        fila_de_cajas.append(caja)
    entradas_2d.append(fila_de_cajas)


def guardar():
    """Se ejecuta al presionar el botón Guardar.
    Toma lo que el usuario escribió en las casillas y lo guarda en las listas."""

    # guardamos los 5 valores del array unidimensional
    for i in range(5):
        valor = entradas_1d[i].get()
        lista_1d[i] = valor

    # guardamos los 9 valores del array bidimensional
    for fila in range(3):
        for columna in range(3):
            valor = entradas_2d[fila][columna].get()
            lista_2d[fila][columna] = valor

    resultado_2.config(state="normal")
    resultado_2.delete("1.0", tk.END)
    resultado_2.config(state="disabled")

    resultado_3.config(state="normal")
    resultado_3.delete("1.0", tk.END)
    resultado_3.config(state="disabled")

    mostrar_resultado(resultado_4, "Valores guardados correctamente.")


boton_guardar = tk.Button(frame_seccion1, text="Guardar", command=guardar,
                           width=15, bg="#4caf50", fg="white",
                           font=("Arial", 10, "bold"), relief="flat")
boton_guardar.pack(pady=(15, 10))


# ------------------------------------------------------
# Función auxiliar para mostrar resultados en las cajas de texto
# ------------------------------------------------------

def mostrar_resultado(caja_texto, texto):
    caja_texto.config(state="normal")     # la habilitamos para poder escribir
    caja_texto.delete("1.0", tk.END)       # borramos lo que tenía antes
    caja_texto.insert(tk.END, texto)       # escribimos el nuevo resultado
    caja_texto.config(state="disabled")    # la volvemos a bloquear (solo lectura)


def crear_seccion(titulo, color_fondo):
    """Crea una sección con título, caja de resultado y devuelve (frame, caja_texto)."""
    frame = tk.Frame(ventana, bg=color_fondo, bd=2, relief="groove")
    frame.pack(fill="x", padx=15, pady=10)

    label = tk.Label(frame, text=titulo, font=("Arial", 13, "bold"), bg=color_fondo)
    label.pack(pady=(10, 5))

    caja_texto = tk.Text(frame, height=3, width=60, font=("Consolas", 10),
                          bg="white", relief="solid", bd=1, state="disabled")
    caja_texto.pack(padx=10, pady=(0, 10))

    return frame, caja_texto


# ======================================================
# SECCIÓN 2: Acceso a elementos (color amarillo)
# ======================================================

frame_seccion2, resultado_2 = crear_seccion("2. Acceso a elementos", "#fff6d5")


def punto_2():
    segundo_elemento = lista_1d[1]
    fila2_col2 = lista_2d[1][1]
    texto = (f"Segundo elemento de la lista unidimensional: {segundo_elemento}\n"
             f"Elemento fila2-columna2 de la lista bidimensional: {fila2_col2}")
    mostrar_resultado(resultado_2, texto)


boton_2 = tk.Button(frame_seccion2, text="Ejecutar punto 2", command=punto_2,
                     bg="#e6b800", fg="white", font=("Arial", 10, "bold"), relief="flat")
boton_2.pack(pady=(0, 10))


# ======================================================
# SECCIÓN 3: Inserción y eliminación (color naranja)
# ======================================================

frame_seccion3, resultado_3 = crear_seccion("3. Inserción y eliminación", "#ffe4d1")


def punto_3():
    lista_1d.insert(2, "Estructura de datos")
    lista_2d[2][2] = None
    texto = (f"Lista unidimensional después de insertar: {lista_1d}\n"
             f"Fila 3 de la bidimensional después de eliminar: {lista_2d[2]}")
    mostrar_resultado(resultado_3, texto)


boton_3 = tk.Button(frame_seccion3, text="Ejecutar punto 3", command=punto_3,
                     bg="#ff8c42", fg="white", font=("Arial", 10, "bold"), relief="flat")
boton_3.pack(pady=(0, 10))


# ======================================================
# SECCIÓN 4: Búsqueda de elementos (color morado)
# ======================================================

frame_seccion4, resultado_4 = crear_seccion("4. Búsqueda de elementos", "#ecdcff")


def punto_4():
    if "Estructura de datos" in lista_1d:
        texto1 = '"Estructura de datos" SI está en la lista unidimensional'
    else:
        texto1 = '"Estructura de datos" NO está (primero ejecuta el punto 3)'

    segunda_fila = lista_2d[1]
    valor_buscado = segunda_fila[0]  # buscamos el primer valor de esa fila, como ejemplo

    if valor_buscado in segunda_fila:
        indice = segunda_fila.index(valor_buscado)
        texto2 = f'El valor "{valor_buscado}" está en la segunda fila, en el índice: {indice}'
    else:
        texto2 = "No se encontró el valor"

    mostrar_resultado(resultado_4, texto1 + "\n" + texto2)


boton_4 = tk.Button(frame_seccion4, text="Ejecutar punto 4", command=punto_4,
                     bg="#9b59b6", fg="white", font=("Arial", 10, "bold"), relief="flat")
boton_4.pack(pady=(0, 10))


ventana.mainloop()