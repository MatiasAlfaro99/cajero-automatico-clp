import tkinter as tk
from tkinter import messagebox
from cajero import CajeroAutomatico

class CajeroGUI:
    def __init__(self, root):
        self.cajero = self.iniciar_cajero()
        
        self.root = root
        self.root.title("Cajero Automático Chileno")
        self.root.geometry("400x350")

        self.crear_widgets()

    def iniciar_cajero(self):
        carga_inicial = {
            20000: 5,
            10000: 5,
            5000: 10,
            2000: 10,
            1000: 20,
            500: 20
        }
        return CajeroAutomatico(carga_inicial)

    def crear_widgets(self):
        self.lbl_titulo = tk.Label(self.root, text="Banco Python", font=("Arial", 16, "bold"))
        self.lbl_titulo.pack(pady=10)

        self.lbl_saldo = tk.Label(self.root, text="Bienvenido", font=("Arial", 12))
        self.lbl_saldo.pack(pady=10)

        self.btn_saldo = tk.Button(self.root, text="Consultar Saldo", command=self.mostrar_saldo)
        self.btn_saldo.pack(pady=5)

        tk.Label(self.root, text="Ingrese monto a retirar:").pack(pady=(20, 5))
        
        self.entry_monto = tk.Entry(self.root)
        self.entry_monto.pack(pady=5)

        self.btn_retirar = tk.Button(self.root, text="Retirar Dinero", command=self.realizar_retiro, bg="#4CAF50", fg="white")
        self.btn_retirar.pack(pady=10)

        self.lbl_resultado = tk.Label(self.root, text="", fg="blue")
        self.lbl_resultado.pack(pady=10)

    def mostrar_saldo(self):
        saldo_actual = self.cajero.consultar_saldo()
        self.lbl_saldo.config(text=f"Saldo Disponible: ${saldo_actual}")

    def realizar_retiro(self):
        try:
            monto_texto = self.entry_monto.get()
            if not monto_texto.isdigit():
                raise ValueError("Debe ingresar un número entero")
            
            monto = int(monto_texto)
            desglose = self.cajero.retirar_dinero(monto)
            
            mensaje = "Retiro exitoso:\n"
            for bill, cant in desglose.items():
                mensaje += f"${bill}: {cant} billete(s)\n"
            
            messagebox.showinfo("Éxito", mensaje)
            self.lbl_resultado.config(text="Retiro completado")
            self.mostrar_saldo()
            self.entry_monto.delete(0, tk.END)

        except ValueError as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = CajeroGUI(root)
    root.mainloop()
