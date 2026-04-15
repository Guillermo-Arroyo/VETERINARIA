import tkinter as tk  # Importa tkinter para crear la interfaz gráfica
from tkinter import ttk  # Importa ttk para usar Combobox
from tkinter import messagebox  # Importa messagebox para mostrar mensajes
from datetime import datetime  # Importa datetime para guardar fecha y hora

# -----------------------------
# DICCIONARIO DE PRECIOS
# -----------------------------
# Aquí definimos el costo base de cada servicio
precios_servicios = {
    "Baño": 50000,
    "Desparasitación": 70000,
    "Vitaminas": 60000,
    "Vacunas": 85000,
    "Internación": 150000,
}


# -----------------------------
# FUNCIÓN PARA CALCULAR EL TOTAL
# -----------------------------
def calcular_total():
    servicio = combo_servicio.get()  # Obtiene el servicio seleccionado del Combobox

    if (
        servicio in precios_servicios
    ):  # Verifica si el servicio existe en el diccionario
        costo_base = precios_servicios[servicio]  # Obtiene el precio base del servicio
        iva = costo_base * 0.10  # Calcula el 10% de IVA
        total = costo_base + iva  # Suma costo base + IVA

        entry_costo_base.config(state="normal")  # Habilita el Entry para poder escribir
        entry_costo_base.delete(0, tk.END)  # Limpia el contenido anterior
        entry_costo_base.insert(0, f"{costo_base:.0f}")  # Inserta el costo base
        entry_costo_base.config(state="readonly")  # Lo vuelve solo lectura

        entry_total.config(state="normal")  # Habilita el Entry del total
        entry_total.delete(0, tk.END)  # Limpia el contenido anterior
        entry_total.insert(0, f"{total:.0f}")  # Inserta el total final
        entry_total.config(state="readonly")  # Lo vuelve solo lectura


# -----------------------------
# FUNCIÓN PARA REGISTRAR Y GUARDAR EN TXT
# -----------------------------
def registrar(event=None):
    nombre_mascota = entry_mascota.get().strip()  # Obtiene el nombre de la mascota
    dueno = entry_dueno.get().strip()  # Obtiene el nombre del dueño
    edad = entry_edad.get().strip()  # Obtiene la edad de la mascota
    motivo = combo_motivo.get().strip()  # Obtiene el motivo de consulta
    servicio = combo_servicio.get().strip()  # Obtiene el servicio seleccionado
    peso = entry_peso.get().strip()  # Obtiene el peso
    raza = entry_raza.get().strip()  # Obtiene la raza
    telefono = entry_telefono.get().strip()  # Obtiene el teléfono
    costo_base = entry_costo_base.get().strip()  # Obtiene el costo base
    total = entry_total.get().strip()  # Obtiene el total final

    # Validación de campos obligatorios
    if (
        not nombre_mascota
        or not dueno
        or not edad
        or not motivo
        or not servicio
        or not peso
        or not raza
        or not telefono
    ):
        messagebox.showwarning(
            "Campos incompletos", "Por favor, complete todos los campos."
        )  # Muestra advertencia
        return  # Sale de la función

    # Fecha y hora actual del registro
    fecha_hora = datetime.now().strftime(
        "%d/%m/%Y %H:%M:%S"
    )  # Formatea fecha y hora actual

    # Texto que se guardará en el archivo
    registro = (
        "----------------------------------------\n"
        f"Fecha y hora: {fecha_hora}\n"
        f"Nombre de la mascota: {nombre_mascota}\n"
        f"Nombre del dueño: {dueno}\n"
        f"Edad de la mascota: {edad}\n"
        f"Motivo de consulta: {motivo}\n"
        f"Servicio: {servicio}\n"
        f"Peso: {peso} kg\n"
        f"Raza: {raza}\n"
        f"Teléfono: {telefono}\n"
        f"Costo base: {costo_base} Gs.\n"
        f"IVA 10% incluido\n"
        f"Costo total: {total} Gs.\n"
    )

    try:
        archivo = open(
            "registro_veterinaria.txt", "a", encoding="utf-8"
        )  # Abre o crea el archivo en modo agregar
        archivo.write(registro)  # Escribe el registro en el archivo
        archivo.close()  # Cierra el archivo

        messagebox.showinfo(
            "Registro exitoso", "La atención fue registrada correctamente."
        )  # Muestra mensaje de éxito

        limpiar_campos()  # Limpia los campos después de guardar

    except:
        messagebox.showerror(
            "Error", "No se pudo guardar la información en el archivo."
        )  # Muestra mensaje de error


# -----------------------------
# FUNCIÓN PARA LIMPIAR CAMPOS
# -----------------------------
def limpiar_campos():
    entry_mascota.delete(0, tk.END)  # Limpia nombre de mascota
    entry_dueno.delete(0, tk.END)  # Limpia nombre del dueño
    entry_edad.delete(0, tk.END)  # Limpia edad
    combo_motivo.set("")  # Limpia motivo
    combo_servicio.set("")  # Limpia servicio
    entry_peso.delete(0, tk.END)  # Limpia peso
    entry_raza.delete(0, tk.END)  # Limpia raza
    entry_telefono.delete(0, tk.END)  # Limpia teléfono

    entry_costo_base.config(state="normal")  # Habilita el campo costo base
    entry_costo_base.delete(0, tk.END)  # Limpia costo base
    entry_costo_base.config(state="readonly")  # Lo vuelve solo lectura

    entry_total.config(state="normal")  # Habilita el campo total
    entry_total.delete(0, tk.END)  # Limpia total
    entry_total.config(state="readonly")  # Lo vuelve solo lectura

    entry_mascota.focus()  # Devuelve el cursor al primer campo


# -----------------------------
# CREAR VENTANA PRINCIPAL
# -----------------------------
ventana = tk.Tk()  # Crea la ventana principal
ventana.title("Veterinaria - Registro de Atención")  # Asigna el título de la ventana
ventana.geometry("700x650")  # Define el tamaño de la ventana
ventana.config(bg="#dff6f0")  # Cambia el color de fondo

# -----------------------------
# TÍTULO
# -----------------------------
titulo = tk.Label(
    ventana,  # Indica que el Label pertenece a la ventana
    text="Sistema de Registro Veterinario",  # Texto que muestra el título
    bg="#dff6f0",  # Color de fondo
    fg="#134e4a",  # Color del texto
    font=("Arial", 20, "bold"),  # Tipo de letra, tamaño y estilo
)
titulo.pack(pady=20)  # Ubica el título con separación vertical

# -----------------------------
# FRAME PRINCIPAL
# -----------------------------
frame = tk.Frame(ventana, bg="#dff6f0")  # Crea un contenedor para organizar los widgets
frame.pack(pady=10)  # Coloca el frame en la ventana

# -----------------------------
# ETIQUETAS Y CAMPOS
# -----------------------------

label_mascota = tk.Label(
    frame, text="Nombre de la mascota:", bg="#dff6f0", font=("Arial", 12)
)
label_mascota.grid(row=0, column=0, padx=10, pady=8, sticky="e")
entry_mascota = tk.Entry(frame, font=("Arial", 12), width=30)
entry_mascota.grid(row=0, column=1, padx=10, pady=8)

label_dueno = tk.Label(
    frame, text="Nombre del dueño:", bg="#dff6f0", font=("Arial", 12)
)
label_dueno.grid(row=1, column=0, padx=10, pady=8, sticky="e")
entry_dueno = tk.Entry(frame, font=("Arial", 12), width=30)
entry_dueno.grid(row=1, column=1, padx=10, pady=8)

label_edad = tk.Label(
    frame, text="Edad de la mascota:", bg="#dff6f0", font=("Arial", 12)
)
label_edad.grid(row=2, column=0, padx=10, pady=8, sticky="e")
entry_edad = tk.Entry(frame, font=("Arial", 12), width=30)
entry_edad.grid(row=2, column=1, padx=10, pady=8)

label_motivo = tk.Label(
    frame, text="Motivo de consulta:", bg="#dff6f0", font=("Arial", 12)
)
label_motivo.grid(row=3, column=0, padx=10, pady=8, sticky="e")
combo_motivo = ttk.Combobox(
    frame,  # El Combobox pertenece al frame
    font=("Arial", 12),  # Fuente del texto
    width=28,  # Ancho del Combobox
    values=[
        "Chequeo general",
        "Dolor",
        "Control",
        "Herida",
        "Fiebre",
        "Vacunación",
        "Otro",
    ],  # Lista desplegable
)
combo_motivo.grid(row=3, column=1, padx=10, pady=8)

label_servicio = tk.Label(frame, text="Servicio:", bg="#dff6f0", font=("Arial", 12))
label_servicio.grid(row=4, column=0, padx=10, pady=8, sticky="e")
combo_servicio = ttk.Combobox(
    frame,  # El Combobox pertenece al frame
    font=("Arial", 12),  # Fuente
    width=28,  # Ancho
    values=[
        "Baño",
        "Desparasitación",
        "Vitaminas",
        "Vacunas",
        "Internación",
    ],  # Servicios disponibles
)
combo_servicio.grid(row=4, column=1, padx=10, pady=8)
combo_servicio.bind(
    "<<ComboboxSelected>>", lambda e: calcular_total()
)  # Cuando elige un servicio, calcula el total

label_peso = tk.Label(frame, text="Peso (kg):", bg="#dff6f0", font=("Arial", 12))
label_peso.grid(row=5, column=0, padx=10, pady=8, sticky="e")
entry_peso = tk.Entry(frame, font=("Arial", 12), width=30)
entry_peso.grid(row=5, column=1, padx=10, pady=8)

label_raza = tk.Label(frame, text="Raza:", bg="#dff6f0", font=("Arial", 12))
label_raza.grid(row=6, column=0, padx=10, pady=8, sticky="e")
entry_raza = tk.Entry(frame, font=("Arial", 12), width=30)
entry_raza.grid(row=6, column=1, padx=10, pady=8)

label_telefono = tk.Label(frame, text="Teléfono:", bg="#dff6f0", font=("Arial", 12))
label_telefono.grid(row=7, column=0, padx=10, pady=8, sticky="e")
entry_telefono = tk.Entry(frame, font=("Arial", 12), width=30)
entry_telefono.grid(row=7, column=1, padx=10, pady=8)

label_costo_base = tk.Label(frame, text="Costo base:", bg="#dff6f0", font=("Arial", 12))
label_costo_base.grid(row=8, column=0, padx=10, pady=8, sticky="e")
entry_costo_base = tk.Entry(frame, font=("Arial", 12), width=30, state="readonly")
entry_costo_base.grid(row=8, column=1, padx=10, pady=8)

label_total = tk.Label(
    frame, text="Costo total con IVA 10%:", bg="#dff6f0", font=("Arial", 12, "bold")
)
label_total.grid(row=9, column=0, padx=10, pady=8, sticky="e")
entry_total = tk.Entry(frame, font=("Arial", 12), width=30, state="readonly")
entry_total.grid(row=9, column=1, padx=10, pady=8)

# -----------------------------
# BOTONES
# -----------------------------
boton_registrar = tk.Button(
    ventana,  # El botón pertenece a la ventana
    text="Registrar",  # Texto del botón
    font=("Arial", 12, "bold"),  # Fuente
    bg="#14b8a6",  # Color de fondo
    fg="white",  # Color del texto
    padx=20,  # Espacio interno horizontal
    pady=10,  # Espacio interno vertical
    command=registrar,  # Función que ejecuta al hacer clic
)
boton_registrar.pack(pady=15)  # Coloca el botón con separación vertical

boton_limpiar = tk.Button(
    ventana,  # El botón pertenece a la ventana
    text="Limpiar",  # Texto del botón
    font=("Arial", 12, "bold"),  # Fuente
    bg="#f97316",  # Color de fondo
    fg="white",  # Color del texto
    padx=20,  # Espacio interno horizontal
    pady=10,  # Espacio interno vertical
    command=limpiar_campos,  # Función que ejecuta al hacer clic
)
boton_limpiar.pack(pady=5)  # Coloca el botón con separación vertical

# -----------------------------
# REGISTRAR PRESIONANDO ENTER
# -----------------------------
ventana.bind("<Return>", registrar)  # Al presionar Enter, ejecuta la función registrar

# -----------------------------
# COLOCAR EL CURSOR EN EL PRIMER CAMPO
# -----------------------------
entry_mascota.focus()  # Coloca el cursor al iniciar en el campo mascota

# -----------------------------
# EJECUTAR LA VENTANA
# -----------------------------
ventana.mainloop()  # Mantiene la aplicación abierta
