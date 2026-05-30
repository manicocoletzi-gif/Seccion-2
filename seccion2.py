from tkinter import *
ventana = Tk()
ventana.title("SIMS - Sistema Hospitalario")
ventana.geometry("600x400")
titulo = Label(
    ventana,
    text="SISTEMA INTEGRAL DE INFORMACIÓN MÉDICA",
    font=("Arial",18,"bold")
)
titulo.pack(pady=20)
subtitulo = Label(
    ventana,
    text="Centro de Registro Clínico",
    font=("Arial",12)
)
subtitulo.pack()
ventana.mainloop()