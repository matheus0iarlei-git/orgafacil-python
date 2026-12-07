
import tkinter as tk
from tkinter import ttk, messagebox


class TelaOrcamentos(tk.Frame):

    def __init__(self, parent, sistema):
        super().__init__(parent, bg="#F5F5F7")

        self.sistema = sistema
        self.fornecedores = {}
        self.produtos = {}

        self.criar_interface()
        self.carregar_opcoes()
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
            text="Registrar orçamento",
            bg="#FFFFFF",
            fg="#252333",
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", pady=(0, 20))

        self.campo_fornecedor = self.criar_campo(
            formulario, "Fornecedor"
        )

        self.campo_produto = self.criar_campo(
            formulario, "Produto"
        )

        self.campo_preco = self.criar_campo(
            formulario, "Preço unitário (R$)"
        )

        self.campo_frete = self.criar_campo(
            formulario, "Frete (R$)"
        )

        self.campo_entrega = self.criar_campo(
            formulario, "Prazo de entrega (dias)"
        )

        self.campo_pagamento = self.criar_campo(
            formulario, "Prazo de pagamento (dias)"
        )

        tk.Button(
            formulario,
            text="Registrar orçamento",
            command=self.cadastrar_orcamento,
            bg="#6652A3",
            fg="#FFFFFF",
            activebackground="#514080",
            activeforeground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9
        ).pack(anchor="w", pady=(5, 0))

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
            text="Orçamentos registrados",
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

    def criar_campo(self, parent, titulo):

        tk.Label(
            parent,
            text=titulo,
            bg="#FFFFFF",
            fg="#454354",
            font=("Segoe UI", 10)
        ).pack(anchor="w")

        if titulo in ("Fornecedor", "Produto"):

            campo = ttk.Combobox(
                parent,
                state="readonly",
                font=("Segoe UI", 10)
            )

        else:

            campo = tk.Entry(
                parent,
                font=("Segoe UI", 10),
                relief="solid",
                bd=1
            )

        campo.pack(
            fill="x",
            ipady=5,
            pady=(4, 12)
        )

        return campo

    def carregar_opcoes(self):

        fornecedores = self.sistema.listar_fornecedores()
        produtos = self.sistema.listar_produtos()

        opcoes_fornecedores = []
        opcoes_produtos = []

        for fornecedor in fornecedores:

            if isinstance(fornecedor, dict):
                identificador = fornecedor["id"]
                nome = fornecedor["nome"]
            else:
                identificador = fornecedor.id
                nome = fornecedor.nome

            exibicao = f"{identificador} - {nome}"

            self.fornecedores[exibicao] = identificador
            opcoes_fornecedores.append(exibicao)

        for produto in produtos:

            if isinstance(produto, dict):
                identificador = produto["id"]
                nome = produto["nome"]
                unidade = produto["unidade"]
            else:
                identificador = produto.id
                nome = produto.nome
                unidade = produto.unidade

            exibicao = f"{identificador} - {nome} ({unidade})"

            self.produtos[exibicao] = identificador
            opcoes_produtos.append(exibicao)

        self.campo_fornecedor["values"] = opcoes_fornecedores
        self.campo_produto["values"] = opcoes_produtos

    def cadastrar_orcamento(self):

        fornecedor_texto = self.campo_fornecedor.get()
        produto_texto = self.campo_produto.get()

        if not fornecedor_texto or not produto_texto:
            messagebox.showerror(
                "Campos obrigatórios",
                "Selecione um fornecedor e um produto."
            )
            return

        fornecedor_id = self.fornecedores[fornecedor_texto]
        produto_id = self.produtos[produto_texto]

        preco = self.campo_preco.get()
        frete = self.campo_frete.get()
        entrega = self.campo_entrega.get()
        pagamento = self.campo_pagamento.get()

        substituir = False

        orcamentos_existentes = (
            self.sistema.buscar_orcamentos_por_produto(produto_id)
        )

        for orcamento in orcamentos_existentes:

            if isinstance(orcamento, dict):
                id_fornecedor = orcamento["fornecedor_id"]
            else:
                id_fornecedor = orcamento.fornecedor_id

            if id_fornecedor == fornecedor_id:

                substituir = messagebox.askyesno(
                    "Orçamento já existente",
                    "Esse fornecedor já possui um orçamento "
                    "para esse produto.\n\n"
                    "Deseja substituir o orçamento anterior?"
                )

                if not substituir:
                    return

                break

        try:
            self.sistema.adicionar_orcamento(
                fornecedor_id,
                produto_id,
                preco,
                frete,
                entrega,
                pagamento,
                substituir=substituir
            )

            self.limpar_campos()
            self.atualizar_lista()

            messagebox.showinfo(
                "Sucesso",
                "Orçamento registrado com sucesso!"
            )

        except ValueError as erro:
            messagebox.showerror(
                "Erro no cadastro",
                str(erro)
            )

    def limpar_campos(self):

        self.campo_preco.delete(0, tk.END)
        self.campo_frete.delete(0, tk.END)
        self.campo_entrega.delete(0, tk.END)
        self.campo_pagamento.delete(0, tk.END)

    def atualizar_lista(self):

        for widget in self.area_lista.winfo_children():
            widget.destroy()

        orcamentos = self.sistema.listar_orcamentos()

        if not orcamentos:

            tk.Label(
                self.area_lista,
                text="Nenhum orçamento registrado.",
                bg="#FFFFFF",
                fg="#858393",
                font=("Segoe UI", 10)
            ).pack(anchor="w")

            return

        for orcamento in orcamentos:

            if isinstance(orcamento, dict):
                fornecedor_id = orcamento["fornecedor_id"]
                produto_id = orcamento["produto_id"]
                preco = orcamento["preco_unitario_centavos"]
                frete = orcamento["frete_centavos"]
                entrega = orcamento["prazo_entrega_dias"]
                pagamento = orcamento["prazo_pagamento_dias"]
            else:
                fornecedor_id = orcamento.fornecedor_id
                produto_id = orcamento.produto_id
                preco = orcamento.preco_unitario_centavos
                frete = orcamento.frete_centavos
                entrega = orcamento.prazo_entrega_dias
                pagamento = orcamento.prazo_pagamento_dias

            fornecedor = self.sistema.buscar_fornecedor(fornecedor_id)
            produto = self.sistema.buscar_produto(produto_id)

            if isinstance(fornecedor, dict):
                nome_fornecedor = fornecedor["nome"]
            else:
                nome_fornecedor = fornecedor.nome

            if isinstance(produto, dict):
                nome_produto = produto["nome"]
            else:
                nome_produto = produto.nome

            linha = tk.Frame(
                self.area_lista,
                bg="#F5F5F7",
                padx=15,
                pady=12
            )
            linha.pack(fill="x", pady=4)

            tk.Label(
                linha,
                text=f"{nome_produto} — {nome_fornecedor}",
                bg="#F5F5F7",
                fg="#252333",
                font=("Segoe UI", 11, "bold")
            ).pack(anchor="w")

            tk.Label(
                linha,
                text=(
                    f"Preço unitário: R$ {preco / 100:.2f}  |  "
                    f"Frete: R$ {frete / 100:.2f}"
                ),
                bg="#F5F5F7",
                fg="#858393",
                font=("Segoe UI", 9)
            ).pack(anchor="w", pady=(3, 0))

            tk.Label(
                linha,
                text=(
                    f"Entrega: {entrega} dias  |  "
                    f"Pagamento: {pagamento} dias"
                ),
                bg="#F5F5F7",
                fg="#858393",
                font=("Segoe UI", 9)
            ).pack(anchor="w", pady=(3, 0))
