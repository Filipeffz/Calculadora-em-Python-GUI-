import tkinter as tk

# Funções da lógica
def clicar(valor):
    atual = visor.get()
    visor.delete(0, tk.END)
    visor.insert(0, atual + str(valor))

def limpar():
    visor.delete(0, tk.END)

def calcular():
    try:
        resultado = eval(visor.get())
        visor.delete(0, tk.END)
        visor.insert(0, str(resultado))
    except Exception:
        visor.delete(0, tk.END)
        visor.insert(0, "Erro")

# 1. Criar a janela principal
janela = tk.Tk()
janela.title("Calculadora")
janela.resizable(False, False)  # Impede redimensionar

# 2. Criar o visor
visor = tk.Entry(
    janela,
    font=("Arial", 20),
    borderwidth=5,
    relief="flat",
    justify="right",
    bg="#f0f0f0"
)
visor.grid(row=0, column=0, columnspan=4, padx=10, pady=15, sticky="we")

# 3. Definir os botões: (texto, linha, coluna)
botoes = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("C", 4, 0), ("0", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for (texto, linha, coluna) in botoes:
    if texto == "=":
        comando = calcular
        cor = "#4CAF50"
        cor_texto = "white"
    elif texto == "C":
        comando = limpar
        cor = "#f44336"
        cor_texto = "white"
    else:
        comando = lambda t=texto: clicar(t)
        cor = "#e0e0e0"
        cor_texto = "black"

    btn = tk.Button(
        janela,
        text=texto,
        font=("Arial", 16),
        width=5,
        height=2,
        bg=cor,
        fg=cor_texto,
        command=comando
    )
    btn.grid(row=linha, column=coluna, padx=4, pady=4)

# 4. Manter a janela aberta
janela.mainloop()