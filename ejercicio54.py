import tkinter
from tkinter import messagebox

# FUNCIONALIDAD
def saludar():
    nombre = caja.get()
    messagebox.showinfo("Saludo", "Hola " + nombre + ", bienvenido")

# INTERFAZ GRÁFICA
ventana = tkinter.Tk()
ventana.title("Ejercicio 54")
ventana.geometry("400x200")

texto = tkinter.Label(ventana, text="Ingrese su nombre:")
texto.grid(row=0, column=0, padx=10, pady=10)

caja = tkinter.Entry(ventana)
caja.grid(row=0, column=1, padx=10, pady=10)

boton = tkinter.Button(ventana, text="Saludar", command=saludar)
boton.grid(row=1, column=1, pady=10)

ventana.mainloop()
