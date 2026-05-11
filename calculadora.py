import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Premium")
        self.root.geometry("350x500")
        self.root.configure(bg="#1e1e1e")
        self.root.resizable(False, False)

        self.equation = ""
        
        # Display
        self.display_var = tk.StringVar()
        self.display = tk.Entry(
            root, 
            textvariable=self.display_var, 
            font=("Segoe UI", 32, "bold"), 
            bg="#1e1e1e", 
            fg="#ffffff", 
            bd=0, 
            justify="right",
            insertbackground="#ffffff"
        )
        self.display.pack(pady=(40, 20), padx=20, fill="x")

        # Container para botões
        self.buttons_frame = tk.Frame(root, bg="#1e1e1e")
        self.buttons_frame.pack(expand=True, fill="both", padx=10, pady=10)

        self.create_buttons()

    def create_buttons(self):
        buttons = [
            'C', '/', '*', '-',
            '7', '8', '9', '+',
            '4', '5', '6', '=',
            '1', '2', '3', '0',
            '.'
        ]

        # Configuração do grid
        for i in range(4):
            self.buttons_frame.grid_columnconfigure(i, weight=1)
        for i in range(5):
            self.buttons_frame.grid_rowconfigure(i, weight=1)

        row = 0
        col = 0

        for button in buttons:
            action = lambda x=button: self.on_button_click(x)
            
            # Estilo especial para operadores e botões de ação
            if button == 'C':
                bg_color = "#ff4d4d"
                fg_color = "white"
            elif button in ['/', '*', '-', '+', '=']:
                bg_color = "#3d3d3d"
                fg_color = "#00d4ff"
            else:
                bg_color = "#2d2d2d"
                fg_color = "white"

            if button == '=':
                btn = tk.Button(
                    self.buttons_frame, text=button, font=("Segoe UI", 18, "bold"),
                    bg="#00d4ff", fg="white", bd=0, relief="flat",
                    activebackground="#00a3cc", activeforeground="white",
                    command=action
                )
                btn.grid(row=row, column=col, rowspan=2, sticky="nsew", padx=5, pady=5)
                # O '=' vai ocupar duas linhas ou algo similar? Vamos ajustar o grid
            else:
                btn = tk.Button(
                    self.buttons_frame, text=button, font=("Segoe UI", 16),
                    bg=bg_color, fg=fg_color, bd=0, relief="flat",
                    activebackground="#444444", activeforeground="white",
                    command=action
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

            col += 1
            if col > 3:
                col = 0
                row += 1

    def on_button_click(self, char):
        if char == 'C':
            self.equation = ""
        elif char == '=':
            try:
                # Avalia a expressão com segurança básica
                self.equation = str(eval(self.equation))
            except Exception as e:
                messagebox.showerror("Erro", "Expressão Inválida")
                self.equation = ""
        else:
            self.equation += str(char)
        
        self.display_var.set(self.equation)

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()