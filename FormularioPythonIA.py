import tkinter as tk
from tkinter import messagebox


class FormularioApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("400x400")
        self.root.title("Formulario")

        # Variable para el género
        self.var_genero = tk.IntVar(value=0)

        # Diccionario de entradas
        self.campos = {}

        # Definir etiquetas y campos
        etiquetas = ["Nombres", "Apellidos", "Telefono", "Edad", "Estatura"]
        for i, texto in enumerate(etiquetas):
            tk.Label(root, text=f"{texto}:").grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = tk.Entry(root, width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.campos[texto.lower()] = entry

        # Género
        tk.Label(root, text="Genero:").grid(row=len(etiquetas), column=0, padx=10, pady=5, sticky="w")
        tk.Radiobutton(root, text="Hombre", variable=self.var_genero, value=1).grid(row=5, column=1, sticky="w")
        tk.Radiobutton(root, text="Mujer", variable=self.var_genero, value=2).grid(row=6, column=1, sticky="w")

        # Botones
        tk.Button(root, text="Guardar", command=self.guardar_valores).grid(row=7, column=0, padx=10, pady=15)
        tk.Button(root, text="Borrar", command=self.limpiar_campos).grid(row=7, column=1, padx=10, pady=15)

    def limpiar_campos(self):
        for entry in self.campos.values():
            entry.delete(0, tk.END)
        self.var_genero.set(0)

    def guardar_valores(self):
        # Obtener datos
        datos = {campo: entry.get().strip() for campo, entry in self.campos.items()}

        # Validación de campos
        if not all(datos.values()) or self.var_genero.get() == 0:
            messagebox.showwarning("Advertencia", "Por favor, complete todos los campos.")
            return

        genero = "Hombre" if self.var_genero.get() == 1 else "Mujer"

        # Crear texto de salida
        texto = (
            f"Nombres: {datos['nombres']}\n"
            f"Apellidos: {datos['apellidos']}\n"
            f"Edad: {datos['edad']} anos\n"
            f"Estatura: {datos['estatura']} m\n"
            f"Telefono: {datos['telefono']}\n"
            f"Genero: {genero}"
        )

        # Guardar en archivo
        with open("3O2025DatosPy.txt", "a", encoding="utf-8") as archivo:
            archivo.write(texto + "\n\n")

        # Mostrar confirmación
        messagebox.showinfo("Informacion", f"Datos guardados con exito:\n\n{texto}")

        # Limpiar después de guardar
        self.limpiar_campos()


# Ejecutar aplicación
if __name__ == "__main__":
    ventana = tk.Tk()
    app = FormularioApp(ventana)
    ventana.mainloop()

