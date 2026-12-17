import json
import os
import sys
import tkinter as tk
from tkinter import messagebox, ttk


def obter_pasta_base():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


ARQUIVO_PRECOS = os.path.join(obter_pasta_base(), "precos_posto.json")

PRECOS_PADRAO = {
    "Gasolina Comum": 5.79,
    "Gasolina Aditivada": 5.99,
    "Etanol": 3.89,
    "Diesel S10": 5.89,
}


def carregar_precos():
    if os.path.exists(ARQUIVO_PRECOS):
        try:
            with open(ARQUIVO_PRECOS, "r", encoding="utf-8") as f:
                dados = json.load(f)
                if isinstance(dados, dict) and dados:
                    return {k: float(v) for k, v in dados.items()}
        except Exception:
            pass
    return PRECOS_PADRAO.copy()


def salvar_precos_json(precos):
    with open(ARQUIVO_PRECOS, "w", encoding="utf-8") as f:
        json.dump(precos, f, indent=4, ensure_ascii=False)


def parse_numero(texto):
    limpo = texto.strip().replace(",", ".")
    if not limpo:
        return None
    return float(limpo)


class CalculadoraPosto:

    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora do Posto - Dinheiro & Litros")
        self.root.geometry("680x360")
        self.root.minsize(620, 340)
        self.root.configure(padx=14, pady=14)

        self.precos = carregar_precos()

        # Topo: Seleção do combustível
        topo = tk.Frame(root)
        topo.pack(fill="x", pady=(0, 10))

        tk.Label(
            topo, text="Combustível:", font=("Segoe UI", 10, "bold")
        ).pack(side="left", padx=(0, 8))

        self.combo_combustivel = ttk.Combobox(
            topo,
            values=list(self.precos.keys()),
            state="readonly",
            font=("Segoe UI", 10),
            width=22,
        )
        self.combo_combustivel.current(0)
        self.combo_combustivel.pack(side="left")
        self.combo_combustivel.bind("<<ComboboxSelected>>", self.ao_trocar_combustivel)

        # Container principal de 2 colunas
        colunas = tk.Frame(root)
        colunas.pack(fill="both", expand=True)
        colunas.columnconfigure(0, weight=1, uniform="lado")
        colunas.columnconfigure(1, weight=1, uniform="lado")
        colunas.rowconfigure(0, weight=1)

        # ================= LADO ESQUERDO: PREÇO E DINHEIRO (R$ -> L) =================
        esq = tk.LabelFrame(
            colunas,
            text=" Esquerda: Preço e Dinheiro (R$ -> Litros) ",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10,
        )
        esq.grid(row=0, column=0, sticky="nsew", padx=(0, 7))

        tk.Label(esq, text="Preço do Litro (R$):", font=("Segoe UI", 9, "bold")).pack(
            anchor="w"
        )
        linha_preco = tk.Frame(esq)
        linha_preco.pack(fill="x", pady=(3, 12))

        self.entry_preco = tk.Entry(linha_preco, font=("Segoe UI", 11))
        self.entry_preco.pack(side="left", fill="x", expand=True)
        self.entry_preco.bind("<Return>", lambda e: self.salvar_preco_atual())

        btn_salvar = tk.Button(
            linha_preco,
            text="Salvar Preço",
            command=self.salvar_preco_atual,
            font=("Segoe UI", 9, "bold"),
            padx=8,
        )
        btn_salvar.pack(side="left", padx=(6, 0))

        tk.Label(
            esq, text="Valor em Dinheiro (R$):", font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")
        self.entry_dinheiro = tk.Entry(esq, font=("Segoe UI", 12))
        self.entry_dinheiro.pack(fill="x", pady=(3, 8))
        self.entry_dinheiro.bind("<Return>", lambda e: self.calcular_por_dinheiro())

        btn_calc_dinheiro = tk.Button(
            esq,
            text="Calcular Litros",
            command=self.calcular_por_dinheiro,
            bg="#1b73e8",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            pady=4,
        )
        btn_calc_dinheiro.pack(fill="x", pady=(0, 10))

        self.lbl_res_esquerda = tk.Label(
            esq,
            text="Litros: --",
            font=("Segoe UI", 12, "bold"),
            fg="#0d652d",
            anchor="w",
        )
        self.lbl_res_esquerda.pack(fill="x")

        # ================= LADO DIREITO: LITROS (L -> R$) =================
        dir_frame = tk.LabelFrame(
            colunas,
            text=" Direita: Litros (Litros -> R$) ",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=10,
        )
        dir_frame.grid(row=0, column=1, sticky="nsew", padx=(7, 0))

        tk.Label(
            dir_frame, text="Quantidade em Litros (L):", font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")
        self.entry_litros = tk.Entry(dir_frame, font=("Segoe UI", 12))
        self.entry_litros.pack(fill="x", pady=(3, 8))
        self.entry_litros.bind("<Return>", lambda e: self.calcular_por_litros())

        btn_calc_litros = tk.Button(
            dir_frame,
            text="Calcular Valor (R$)",
            command=self.calcular_por_litros,
            bg="#137333",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            pady=4,
        )
        btn_calc_litros.pack(fill="x", pady=(0, 10))

        self.lbl_res_direita = tk.Label(
            dir_frame,
            text="Total a pagar: R$ --",
            font=("Segoe UI", 12, "bold"),
            fg="#0d652d",
            anchor="w",
        )
        self.lbl_res_direita.pack(fill="x")

        btn_limpar = tk.Button(
            dir_frame,
            text="Limpar Campos",
            command=self.limpar_campos,
            font=("Segoe UI", 9),
            pady=3,
        )
        btn_limpar.pack(side="bottom", fill="x")

        self.carregar_preco_no_campo()

    def obter_preco_ativo(self):
        preco = parse_numero(self.entry_preco.get())
        if preco is None or preco <= 0:
            messagebox.showerror("Preço inválido", "Informe um preço por litro maior que zero.")
            return None
        return preco

    def carregar_preco_no_campo(self):
        comb = self.combo_combustivel.get()
        preco = self.precos.get(comb, 0.0)
        self.entry_preco.delete(0, tk.END)
        self.entry_preco.insert(0, f"{preco:.2f}".replace(".", ","))

    def ao_trocar_combustivel(self, event=None):
        self.carregar_preco_no_campo()

    def salvar_preco_atual(self):
        preco = self.obter_preco_ativo()
        if preco is None:
            return
        comb = self.combo_combustivel.get()
        self.precos[comb] = preco
        salvar_precos_json(self.precos)
        self.entry_preco.delete(0, tk.END)
        self.entry_preco.insert(0, f"{preco:.2f}".replace(".", ","))
        messagebox.showinfo("Salvo", f"Preço de {comb} salvo em precos_posto.json.")

    def calcular_por_dinheiro(self):
        preco = self.obter_preco_ativo()
        if preco is None:
            return
        try:
            dinheiro = parse_numero(self.entry_dinheiro.get())
            if dinheiro is None or dinheiro <= 0:
                raise ValueError
            litros = dinheiro / preco
            self.lbl_res_esquerda.config(
                text=f"Litros: {litros:.3f} L".replace(".", ",")
            )
        except ValueError:
            messagebox.showerror("Valor inválido", "Digite um valor em R$ válido (ex: 50 ou 25,50).")

    def calcular_por_litros(self):
        preco = self.obter_preco_ativo()
        if preco is None:
            return
        try:
            litros = parse_numero(self.entry_litros.get())
            if litros is None or litros <= 0:
                raise ValueError
            total = litros * preco
            self.lbl_res_direita.config(
                text=f"Total a pagar: R$ {total:.2f}".replace(".", ",")
            )
        except ValueError:
            messagebox.showerror("Litros inválidos", "Digite uma quantidade de litros válida (ex: 15 ou 12,5).")

    def limpar_campos(self):
        self.entry_dinheiro.delete(0, tk.END)
        self.entry_litros.delete(0, tk.END)
        self.lbl_res_esquerda.config(text="Litros: --")
        self.lbl_res_direita.config(text="Total a pagar: R$ --")
        self.entry_dinheiro.focus()


if __name__ == "__main__":
    app = CalculadoraPosto(tk.Tk())
    app.root.mainloop()