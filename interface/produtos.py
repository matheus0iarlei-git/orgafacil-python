
import tkinter as tk
from tkinter import messagebox, ttk


class TelaProdutos(tk.Frame):

    def __init__(self, parent, sistema):
        super().__init__(parent, bg="#F5F5F7")

        self.sistema = sistema

        self.criar_interface()
        self.atualizar_lista()

    def criar_interface(self):

        formulario = tk.Frame(
            self,
            bg="#FFFFFF",
            padx=25,
            pady=20
        )
        formulario.pack(
            fill="x",
            padx=35,
            pady=10
        )

        tk.Label(
            formulario,
            text="Cadastrar produto",
            bg="#FFFFFF",
            fg="#252333",
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 20))

        tk.Label(
            formulario,
            text="Nome do produto",
            bg="#FFFFFF",
            fg="#454354",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        self.campo_nome = tk.Entry(
            formulario,
            font=("Segoe UI", 11),
            relief="solid",
            bd=1
        )
        self.campo_nome.pack(
            fill="x",
            ipady=8,
            pady=(5, 15)
        )

        tk.Label(
            formulario,
            text="Unidade de medida",
            bg="#FFFFFF",
            fg="#454354",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        self.campo_unidade = ttk.Combobox(
            formulario,
            values=["un", "caixa", "pacote", "kg", "L"],
            state="readonly",
            font=("Segoe UI", 11)
        )
        self.campo_unidade.pack(
            fill="x",
            ipady=5,
            pady=(5, 20)
        )
        self.campo_unidade.set("un")

        tk.Button(
            formulario,
            text="Cadastrar produto",
            command=self.cadastrar_produto,
            bg="#6652A3",
            fg="#FFFFFF",
            activebackground="#514080",
            activeforeground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9
        ).pack(anchor="w")

        lista = tk.Frame(
            self,
            bg="#FFFFFF",
            padx=25,
            pady=20
        )
        lista.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=10
        )

        tk.Label(
            lista,
            text="Produtos cadastrados",
            bg="#FFFFFF",
            fg="#252333",
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 15))

        self.area_lista = tk.Frame(
            lista,
            bg="#FFFFFF"
        )
        self.area_lista.pack(
            fill="both",
            expand=True
        )

    def cadastrar_produto(self):

        nome = self.campo_nome.get()
        unidade = self.campo_unidade.get()

        try:
            self.sistema.adicionar_produto(
                nome,
                unidade
            )

            self.campo_nome.delete(0, tk.END)

            self.atualizar_lista()

            messagebox.showinfo(
                "Sucesso",
                "Produto cadastrado com sucesso!"
            )

        except ValueError as erro:
            messagebox.showerror(
                "Erro no cadastro",
                str(erro)
            )

    def atualizar_lista(self):

        for widget in self.area_lista.winfo_children():
            widget.destroy()

        produtos = self.sistema.listar_produtos()

        if not produtos:

            tk.Label(
                self.area_lista,
                text="Nenhum produto cadastrado.",
                bg="#FFFFFF",
                fg="#858393",
                font=("Segoe UI", 10)
            ).pack(anchor="w")

            return

        for produto in produtos:

            if isinstance(produto, dict):
                nome = produto["nome"]
                unidade = produto["unidade"]
            else:
                nome = produto.nome
                unidade = produto.unidade

            linha = tk.Frame(
                self.area_lista,
                bg="#F5F5F7",
                padx=15,
                pady=12
            )
            linha.pack(
                fill="x",
                pady=4
            )

            tk.Label(
                linha,
                text=nome,
                bg="#F5F5F7",
                fg="#252333",
                font=("Segoe UI", 11, "bold")
            ).pack(anchor="w")

            tk.Label(
                linha,
                text=f"Unidade: {unidade}",
                bg="#F5F5F7",
                fg="#858393",
                font=("Segoe UI", 9)
            ).pack(anchor="w", pady=(3, 0))
