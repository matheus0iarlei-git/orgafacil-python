
import tkinter as tk
from tkinter import ttk, messagebox

from validacoes import ler_quantidade, formatar_dinheiro


class TelaComparacao(tk.Frame):

    def __init__(self, parent, sistema):
        super().__init__(parent, bg="#F5F5F7")

        self.sistema = sistema
        self.produtos = {}

        self.criar_interface()
        self.carregar_produtos()

    def criar_interface(self):

        formulario = tk.Frame(
            self,
            bg="#FFFFFF",
            padx=25,
            pady=20
        )
        formulario.pack(fill="x", padx=35, pady=10)

        tk.Label(
            formulario,
            text="Comparar orçamentos",
            bg="#FFFFFF",
            fg="#252333",
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 15))

        tk.Label(
            formulario,
            text="Produto",
            bg="#FFFFFF",
            fg="#555366",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        self.campo_produto = ttk.Combobox(
            formulario,
            state="readonly",
            font=("Segoe UI", 10),
            width=35
        )
        self.campo_produto.pack(anchor="w", pady=(5, 12))

        tk.Label(
            formulario,
            text="Quantidade",
            bg="#FFFFFF",
            fg="#555366",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        self.campo_quantidade = tk.Entry(
            formulario,
            font=("Segoe UI", 11),
            relief="solid",
            bd=1,
            width=38
        )
        self.campo_quantidade.pack(anchor="w", pady=(5, 15))

        tk.Button(
            formulario,
            text="Comparar fornecedores",
            command=self.comparar,
            bg="#6C55B5",
            fg="#FFFFFF",
            activebackground="#57439B",
            activeforeground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=10
        ).pack(anchor="w")

        self.area_resultados = tk.Frame(
            self,
            bg="#F5F5F7"
        )
        self.area_resultados.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=15
        )

    def carregar_produtos(self):

        produtos = self.sistema.listar_produtos()

        opcoes = []

        for produto in produtos:
            produto_id = produto["id"]
            nome = produto["nome"]
            unidade = produto["unidade"]

            texto = f"{produto_id} - {nome} ({unidade})"

            self.produtos[texto] = produto
            opcoes.append(texto)

        self.campo_produto["values"] = opcoes

    def comparar(self):

        produto_selecionado = self.campo_produto.get()
        quantidade_texto = self.campo_quantidade.get()

        if not produto_selecionado:
            messagebox.showwarning(
                "Atenção",
                "Selecione um produto."
            )
            return

        produto = self.produtos[produto_selecionado]

        try:
            quantidade = ler_quantidade(
                quantidade_texto,
                produto["unidade"]
            )

            resultados = self.sistema.comparar_orcamentos(
                produto["id"],
                quantidade
            )

        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
            return

        for widget in self.area_resultados.winfo_children():
            widget.destroy()

        tk.Label(
            self.area_resultados,
            text="Resultado da comparação",
            bg="#F5F5F7",
            fg="#252333",
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 12))

        for resultado in resultados:

            destaque = resultado.get("menor_custo", False)

            cor_borda = "#6C55B5" if destaque else "#E5E3EB"

            card = tk.Frame(
                self.area_resultados,
                bg="#FFFFFF",
                highlightbackground=cor_borda,
                highlightthickness=2 if destaque else 1,
                padx=18,
                pady=15
            )
            card.pack(fill="x", pady=6)

            tk.Label(
                card,
                text=resultado["fornecedor"],
                bg="#FFFFFF",
                fg="#252333",
                font=("Segoe UI", 12, "bold")
            ).pack(anchor="w")

            tk.Label(
                card,
                text=f"Preço unitário: {formatar_dinheiro(resultado['preco_unitario_centavos'])}",
                bg="#FFFFFF",
                fg="#666477",
                font=("Segoe UI", 10)
            ).pack(anchor="w", pady=(8, 0))

            tk.Label(
                card,
                text=f"Frete: {formatar_dinheiro(resultado['frete_centavos'])}",
                bg="#FFFFFF",
                fg="#666477",
                font=("Segoe UI", 10)
            ).pack(anchor="w", pady=2)

            tk.Label(
                card,
                text=f"Entrega: {resultado['prazo_entrega_dias']} dias | Pagamento: {resultado['prazo_pagamento_dias']} dias",
                bg="#FFFFFF",
                fg="#666477",
                font=("Segoe UI", 10)
            ).pack(anchor="w", pady=2)

            tk.Label(
                card,
                text=f"Custo total: {formatar_dinheiro(resultado['total_centavos'])}",
                bg="#FFFFFF",
                fg="#252333",
                font=("Segoe UI", 13, "bold")
            ).pack(anchor="w", pady=(8, 0))

            if destaque:
                tk.Label(
                    card,
                    text="MENOR CUSTO",
                    bg="#FFFFFF",
                    fg="#6C55B5",
                    font=("Segoe UI", 9, "bold")
                ).pack(anchor="w", pady=(5, 0))
