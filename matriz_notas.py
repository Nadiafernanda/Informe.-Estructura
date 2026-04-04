import tkinter as tk
from tkinter import messagebox

FONDO = "#8FC7DD"
TEXTO = "black"

# -------------------------------
# Ventana principal
# -------------------------------
ventana = tk.Tk()
ventana.title("Matriz de Notas - Promedios")
ventana.geometry("800x600")
ventana.configure(bg=FONDO)

# -------------------------------
# Variables globales
# -------------------------------
entradas = []  # matriz de Entry
frame_matriz = None

# -------------------------------
# Función: crear matriz de entradas
# -------------------------------
def crear_matriz():
    global entradas, frame_matriz

    # Limpiar matriz anterior
    if frame_matriz:
        frame_matriz.destroy()

    entradas = []

    try:
        estudiantes = int(entry_estudiantes.get())
        evaluaciones = int(entry_evaluaciones.get())

        if estudiantes <= 0 or evaluaciones <= 0:
            raise ValueError

    except:
        messagebox.showerror("Error", "Ingrese números válidos mayores a 0")
        return

    frame_matriz = tk.Frame(ventana, bg=FONDO)
    frame_matriz.pack(pady=10)

    for i in range(estudiantes):
        fila = []
        for j in range(evaluaciones):
            e = tk.Entry(
                frame_matriz,
                width=5,
                bg="white",
                fg="black",
                justify="center",
            )
            e.grid(row=i, column=j, padx=5, pady=5)
            fila.append(e)
        entradas.append(fila)

# -------------------------------
# Función: calcular promedios
# -------------------------------
def calcular():
    if not entradas:
        messagebox.showerror("Error", "Primero cree la matriz")
        return

    try:
        notas = []

        for fila in entradas:
            fila_notas = []
            for e in fila:
                nota = float(e.get())
                if nota < 0 or nota > 10:
                    raise ValueError
                fila_notas.append(nota)
            notas.append(fila_notas)

    except:
        messagebox.showerror("Error", "Todas las notas deben ser números entre 0 y 10")
        return

    estudiantes = len(notas)
    evaluaciones = len(notas[0])

    # Promedio por estudiante
    promedios_est = []
    for fila in notas:
        promedios_est.append(sum(fila) / evaluaciones)

    # Promedio por evaluación
    promedios_eval = []
    for j in range(evaluaciones):
        suma = 0
        for i in range(estudiantes):
            suma += notas[i][j]
        promedios_eval.append(suma / estudiantes)

    # Mejor promedio
    mejor = max(promedios_est)
    indice = promedios_est.index(mejor)

    # Mostrar resultados
    texto_resultado.delete("1.0", tk.END)

    texto_resultado.insert(tk.END, "Promedios por estudiante:\n")
    for i, p in enumerate(promedios_est):
        texto_resultado.insert(tk.END, f"Estudiante {i} → {p:.2f}\n")

    texto_resultado.insert(tk.END, "\nPromedios por evaluación:\n")
    for j, p in enumerate(promedios_eval):
        texto_resultado.insert(tk.END, f"Eval {j} → {p:.2f}\n")

    texto_resultado.insert(
        tk.END,
        f"\nMejor promedio:\nEstudiante {indice} con {mejor:.2f}"
    )

# -------------------------------
# Función: limpiar todo
# -------------------------------
def limpiar():
    global frame_matriz, entradas
    if frame_matriz:
        frame_matriz.destroy()
    entradas = []
    texto_resultado.delete("1.0", tk.END)
    entry_estudiantes.delete(0, tk.END)
    entry_evaluaciones.delete(0, tk.END)

# -------------------------------
# Interfaz
# -------------------------------
frame_inputs = tk.Frame(ventana, bg=FONDO)
frame_inputs.pack(pady=10)

# --- Estudiantes (lado izquierdo) ---
tk.Label(frame_inputs, text="Estudiantes:", bg=FONDO, fg=TEXTO)\
    .grid(row=0, column=0, sticky="e")

entry_estudiantes = tk.Entry(frame_inputs, width=8, justify="center")
entry_estudiantes.grid(row=0, column=1, sticky="w")

# --- Evaluaciones (lado derecho) ---
tk.Label(frame_inputs, text="Evaluaciones:", bg=FONDO, fg=TEXTO)\
    .grid(row=0, column=2, sticky="e")

entry_evaluaciones = tk.Entry(frame_inputs, width=8, justify="center")
entry_evaluaciones.grid(row=0, column=3, sticky="w")

tk.Button(
    frame_inputs,
    text="Crear matriz",
    command=crear_matriz,
    bg="#1E88E5",
    fg="white",
).grid(row=0, column=4, padx=10)

tk.Button(
    ventana,
    text="Calcular ",
    command=calcular,
    bg="#43A047",
    fg="white",
    width=15,
).pack(pady=5)

tk.Button(
    ventana,
    text="Limpiar",
    command=limpiar,
    bg="#D32F2F",
    fg="white",
).pack(pady=5)

texto_resultado = tk.Text(
    ventana,
    width=70,
    height=15,
    bg="#F5F5DC",
    fg="black",
    insertbackground="black",
)
texto_resultado.pack(pady=10)

ventana.mainloop()
