import tkinter as tk
from tkinter import messagebox

def limpiar_campos():
    for widget in [txtNombre, txtApellido, txtEdad, txtEstatura, txtTelefono]:
        widget.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    nombre = txtNombre.get().strip()
    apellidos = txtApellido.get().strip()
    edad = txtEdad.get().strip()
    estatura = txtEstatura.get().strip()
    telefono = txtTelefono.get().strip()

    genero = ""
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"

    if not all([nombre, apellidos, edad, estatura, telefono]):
        messagebox.showwarning("Campos incompletos", "Por favor, llena todos los campos antes de guardar.")
        return

    datos = (
        f"Nombres: {nombre}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anos\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )

    try:
        with open("302024Datos.txt", "a") as archivo:
            archivo.write(datos + "\n\n")
        messagebox.showinfo("Informacion", "✅ Datos guardados con exito:\n\n" + datos)
        limpiar_campos()
    except Exception as e:
        messagebox.showerror("Error", f"❌ No se pudo guardar el archivo:\n{e}")


ventana = tk.Tk()
ventana.geometry("520x550")
ventana.title(" Formulario de Registro")
ventana.configure(bg="#f0f4f7")

# Estilos
label_style = {"bg": "#f0f4f7", "font": ("Arial", 12, "bold")}
entry_style = {"font": ("Arial", 12), "width": 40}
button_style = {"font": ("Arial", 12, "bold"), "bg": "#4CAF50", "fg": "white", "width": 15, "height": 2}

var_genero = tk.IntVar()

# Campos
tk.Label(ventana, text="👤 Nombre:", **label_style).pack(pady=5)
txtNombre = tk.Entry(ventana, **entry_style)
txtNombre.pack()

tk.Label(ventana, text="👥 Apellidos:", **label_style).pack(pady=5)
txtApellido = tk.Entry(ventana, **entry_style)
txtApellido.pack()

tk.Label(ventana, text=" Telfono:", **label_style).pack(pady=5)
txtTelefono = tk.Entry(ventana, **entry_style)
txtTelefono.pack()

tk.Label(ventana, text=" Edad:", **label_style).pack(pady=5)
txtEdad = tk.Entry(ventana, **entry_style)
txtEdad.pack()

tk.Label(ventana, text=" Estatura:", **label_style).pack(pady=5)
txtEstatura = tk.Entry(ventana, **entry_style)
txtEstatura.pack()

tk.Label(ventana, text="Sexo:", **label_style).pack(pady=5)
frameGenero = tk.Frame(ventana, bg="#f0f4f7")
frameGenero.pack()
tk.Radiobutton(frameGenero, text=" Hombre", variable=var_genero, value=1, bg="#f0f4f7", font=("Arial", 11)).pack(side="left", padx=10)
tk.Radiobutton(frameGenero, text=" Mujer", variable=var_genero, value=2, bg="#f0f4f7", font=("Arial", 11)).pack(side="left", padx=10)

# Botones
frameBotones = tk.Frame(ventana, bg="#f0f4f7")
frameBotones.pack(pady=20)
tk.Button(frameBotones, text=" Borrar", command=borrar_fun, **button_style).pack(side="left", padx=10)
tk.Button(frameBotones, text=" Guardar", command=guardar_valores, **button_style).pack(side="left", padx=10)

ventana.mainloop()