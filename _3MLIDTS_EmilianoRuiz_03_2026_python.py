import tkinter as tk
from tkinter import messagebox

def mostrar_bienvenida(nombre):
    if not nombre.strip():
        messagebox.showwarning("Advertencia", "Por favor ingrese su nombre")
        return
    
    ventana_bienvenida = tk.Toplevel()
    ventana_bienvenida.title("Bienvenida")
    ventana_bienvenida.geometry("400x200")
    ventana_bienvenida.configure(bg="white")
    
    mensaje = tk.Label(
        ventana_bienvenida,
        text=f"Bienvenido {nombre} a programacion avanzada",
        font=("Arial", 14),
        bg="white",
        wraplength=350
    )
    mensaje.pack(expand=True, pady=20)
    
    btn_cerrar_bienvenida = tk.Button(
        ventana_bienvenida,
        text="Cerrar",
        command=ventana_bienvenida.destroy,
        width=15,
        height=2
    )
    btn_cerrar_bienvenida.pack(pady=10)

def main():
    ventana = tk.Tk()
    ventana.title("Actividad 01 - Programacion avanzada")
    ventana.geometry("400x300")
    ventana.configure(bg="white")
    
    frame_principal = tk.Frame(ventana, bg="white")
    frame_principal.pack(expand=True)
    
    label_nombre = tk.Label(
        frame_principal,
        text="Nombre:",
        font=("Arial", 12),
        bg="white"
    )
    label_nombre.pack(pady=(0, 5))
    
    entry_nombre = tk.Entry(
        frame_principal,
        font=("Arial", 11),
        width=30,
        justify="center"
    )
    entry_nombre.pack(pady=(0, 20))
    entry_nombre.focus()
    
    frame_botones = tk.Frame(frame_principal, bg="white")
    frame_botones.pack()
    
    btn_aceptar = tk.Button(
        frame_botones,
        text="Aceptar",
        command=lambda: mostrar_bienvenida(entry_nombre.get()),
        width=12,
        height=2,
        bg="#4CAF50",
        fg="white",
        font=("Arial", 10, "bold")
    )
    btn_aceptar.pack(side=tk.LEFT, padx=5)
    
    btn_cerrar = tk.Button(
        frame_botones,
        text="Cerrar",
        command=ventana.quit,
        width=12,
        height=2,
        bg="#f44336",
        fg="white",
        font=("Arial", 10, "bold")
    )
    btn_cerrar.pack(side=tk.LEFT, padx=5)
    
    entry_nombre.bind('<Return>', lambda event: mostrar_bienvenida(entry_nombre.get()))
    
    ventana.mainloop()

if __name__ == "__main__":
    main()
