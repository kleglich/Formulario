import tkinter as ventana
from tkinter import messagebox

class Formulario:
    def __init__(self):
        self.formulario = None
        self.campos = {}
        self.almacenamiento = []
        self.label_estado = None
        
    def iniciar_ventana(self):
        self.formulario = ventana.Tk()
        self.formulario.title("Registro de usuario")
        self.formulario.geometry("500x700")
        self.formulario.resizable(False, True)
        self.formulario.configure(bg="red", cursor="hand2")
        return self.formulario
    
    def iniciar_preguntas(self):
        nombres_campos = ["Nombre", "Apellido", "Cédula", "Celular", "Ciudad"]
        
        for nombre in nombres_campos:
            lbl = ventana.Label(self.formulario, text=f"Ingrese su {nombre}:")
            lbl.config(padx=5, pady=5, borderwidth=2, fg="blue")
            lbl.pack()
            entry = ventana.Entry(self.formulario)
            entry.configure(bg="yellow")
            entry.pack(pady=5)
            self.campos[nombre] = entry
        
        self.label_estado = ventana.Label(self.formulario, text="Estado: Pendiente", bg="red", fg="white")
        self.label_estado.pack(pady=10)
        
        boton_enviar = ventana.Button(
            self.formulario, 
            text="Registrar", 
            command=self.funcion_general,
            bg="blue",
            fg="white"
        )
        boton_enviar.pack(pady=20)

    def validar_datos(self):
        for nombre, entry in self.campos.items():
            if not entry.get().strip():
                return False
        return True

    def guardar_informacion(self):
        datos_capturados = {nombre: entry.get() for nombre, entry in self.campos.items()}
        self.almacenamiento.append(datos_capturados)
        print("Información en almacenamiento:", self.almacenamiento)

    def funcion_general(self):
        if self.validar_datos():
            self.label_estado.config(text="Estado: Campos Válidos (Llenos)", fg="lightgreen")
            self.guardar_informacion()
            messagebox.showinfo("Éxito", "Datos guardados correctamente")
            for e in self.campos.values(): e.delete(0, ventana.END)
        else:
            self.label_estado.config(text="Estado: Campos Vacíos", fg="black")
            messagebox.showwarning("Atención", "Todos los campos deben estar diligenciados")
