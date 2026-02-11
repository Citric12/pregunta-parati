import tkinter as tk
import random
import math

# -----------------------------
# FUNCIONES
# -----------------------------

def mover_boton(event):
    nuevo_x = random.randint(50, 320)
    nuevo_y = random.randint(140, 240)
    boton_no.place(x=nuevo_x, y=nuevo_y)

    frases = [
        "¿Segura? 😆",
        "Piénsalo bien 😂",
        "Ese botón no funciona 😌",
        "No seas tímida 😏",
        "JAJA intenta otra vez 😜"
    ]

    etiqueta.config(text=random.choice(frases))


def respuesta_si():
    etiqueta.config(text="¡Sabía que dirías que sí! ❤️🥰")

    # Efecto de vibración
    for _ in range(10):
        x = ventana.winfo_x()
        y = ventana.winfo_y()
        ventana.geometry(f"+{x + random.randint(-10,10)}+{y + random.randint(-10,10)}")
        ventana.update()

    lanzar_corazones()


# -----------------------------
# CORAZONES ANIMADOS
# -----------------------------

corazones = []

def crear_corazon():
    x = random.randint(0, 400)
    y = 300
    size = random.randint(10, 20)

    corazon = canvas.create_text(
        x, y,
        text="💖",
        font=("Arial", size)
    )

    corazones.append(corazon)


def animar_corazones():
    for corazon in corazones:
        canvas.move(corazon, 0, -2)

        coords = canvas.coords(corazon)
        if coords[1] < 0:
            canvas.coords(corazon, random.randint(0, 400), 300)

    ventana.after(50, animar_corazones)


def lanzar_corazones():
    for _ in range(20):
        crear_corazon()


# -----------------------------
# VENTANA
# -----------------------------

ventana = tk.Tk()
ventana.title("Pregunta MUY importante ❤️")
ventana.geometry("400x300")
ventana.config(bg="#ffe4ec")

canvas = tk.Canvas(ventana, width=400, height=300, bg="#ffe4ec", highlightthickness=0)
canvas.place(x=0, y=0)

# Texto principal
etiqueta = tk.Label(
    ventana,
    text="¿Quieres salir conmigo? 💕",
    font=("Helvetica", 16, "bold"),
    bg="#ffe4ec",
    fg="#d63384"
)
etiqueta.pack(pady=30)

# Botón SI
boton_si = tk.Button(
    ventana,
    text="Sí 💘",
    font=("Helvetica", 12, "bold"),
    bg="#ff85a2",
    fg="white",
    activebackground="#ff5c8a",
    width=10,
    height=2,
    command=respuesta_si,
    bd=0
)
boton_si.place(x=80, y=170)

# Botón NO
boton_no = tk.Button(
    ventana,
    text="No 😢",
    font=("Helvetica", 12, "bold"),
    bg="#6c757d",
    fg="white",
    activebackground="#5a6268",
    width=10,
    height=2,
    bd=0
)
boton_no.place(x=220, y=170)

boton_no.bind("<Enter>", mover_boton)

animar_corazones()

ventana.mainloop()
