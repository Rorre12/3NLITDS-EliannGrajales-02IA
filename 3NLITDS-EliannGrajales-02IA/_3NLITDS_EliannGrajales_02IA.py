from tkinter import *
import tkinter as tk
from tkinter import ttk

# Crear ventana principal
raiz = tk.Tk()
raiz.title("Primera Ventana Mejorada")
raiz.geometry("600x450")
raiz.configure(bg="#E8F6EF")  # Fondo en tono suave

# Frame superior decorativo
frame_titulo = tk.Frame(raiz, bg="#1FAB89", height=80)
frame_titulo.pack(fill="x")

titulo = tk.Label(frame_titulo, text="Bienvenido a la Aplicacion",
                  font=("Helvetica", 18, "bold"),
                  fg="white", bg="#1FAB89")
titulo.pack(pady=20)

# Etiqueta y entrada de texto
label_nombre = tk.Label(raiz, text="Ingrese nombre:", 
                        font=("Arial", 12), bg="#E8F6EF", fg="#0F3057")
label_nombre.place(x=100, y=120)

entrada = tk.Entry(raiz, font=("Arial", 12), fg="#333333", bg="white", relief="solid")
entrada.place(x=250, y=120, width=200)

# Combobox
label_opcion = tk.Label(raiz, text="Seleccione una opcion:", 
                        font=("Arial", 12), bg="#E8F6EF", fg="#0F3057")
label_opcion.place(x=100, y=170)

combo = ttk.Combobox(raiz, values=["Opcion 1", "Opcion 2", "Opcion 3"], state="readonly")
combo.place(x=250, y=170, width=200)

# Checkbutton
check_var = tk.BooleanVar()
check = tk.Checkbutton(raiz, text="Acepto los terminos", variable=check_var,
                       font=("Arial", 11), bg="#E8F6EF", fg="#1A1A1A")
check.place(x=250, y=210)

# Botones
def mostrar_mensaje():
    nombre = entrada.get()
    opcion = combo.get()
    aceptar = "Si" if check_var.get() else "No"
    salida.config(text=f"Hola {nombre}, elegiste {opcion}. Aceptaste terminos: {aceptar}")

boton = tk.Button(raiz, text="Enviar", font=("Arial", 12, "bold"),
                  bg="#62D2A2", fg="white", activebackground="#3C9D9B",
                  relief="flat", command=mostrar_mensaje)
boton.place(x=200, y=270, width=100, height=40)

boton_salir = tk.Button(raiz, text="Salir", font=("Arial", 12, "bold"),
                        bg="#FF6B6B", fg="white", relief="flat",
                        command=raiz.destroy)
boton_salir.place(x=320, y=270, width=100, height=40)

# Etiqueta de salida
salida = tk.Label(raiz, text="", font=("Arial", 12, "italic"),
                  bg="#E8F6EF", fg="#1F4068")
salida.place(x=100, y=330, width=400)

# Iniciar ventana
raiz.mainloop()

