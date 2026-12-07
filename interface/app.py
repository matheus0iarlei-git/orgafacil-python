
import tkinter as tk

from interface.fornecedores import TelaFornecedores
from interface.produtos import TelaProdutos
from interface.orcamentos import TelaOrcamentos
from interface.comparacao import TelaComparacao
from interface.visao_geral import TelaVisaoGeral


class Aplicacao(tk.Tk):

    def __init__(self, sistema):
        super().__init__()

        self.sistema = sistema

        self.title("OrçaFácil")
        self.geometry("1100x700")
        self.minsize(900, 600)

        self.configure(bg="#F5F5F7")

        self.criar_layout()
        self.criar_menu()
        self.criar_botoes_menu()
        self.criar_cabecalho()
        self.criar_area_telas()

        self.mudar_pagina("Visão geral")

    def criar_layout(self):

        self.container = tk.Frame(
            self,
            bg="#F5F5F7"
        )
        self.container.pack(
            fill="both",
            expand=True
        )

        self.menu_lateral = tk.Frame(
            self.container,
            bg="#29243D",
            width=230
        )
        self.menu_lateral.pack(
            side="left",
            fill="y"
        )

        self.menu_lateral.pack_propagate(False)

        self.area_conteudo = tk.Frame(
            self.container,
            bg="#F5F5F7"
        )
        self.area_conteudo.pack(
            side="right",
            fill="both",
            expand=True
        )

    def criar_menu(self):

        titulo = tk.Label(
            self.menu_lateral,
            text="OrçaFácil",
            bg="#29243D",
            fg="#FFFFFF",
            font=("Segoe UI", 21, "bold")
        )
        titulo.pack(
            anchor="w",
            padx=25,
            pady=(30, 10)
        )

        subtitulo = tk.Label(
            self.menu_lateral,
            text="GESTÃO DE ORÇAMENTOS",
            bg="#29243D",
            fg="#A9A3BE",
            font=("Segoe UI", 8, "bold")
        )
        subtitulo.pack(
            anchor="w",
            padx=27,
            pady=(0, 40)
        )

    def criar_botoes_menu(self):

        opcoes = [
            "Visão geral",
            "Fornecedores",
            "Produtos",
            "Orçamentos",
            "Comparação"
        ]

        for opcao in opcoes:

            botao = tk.Button(
                self.menu_lateral,
                text=opcao,
                command=lambda nome=opcao: self.mudar_pagina(nome),
                bg="#29243D",
                fg="#D8D4E8",
                activebackground="#443B60",
                activeforeground="#FFFFFF",
                font=("Segoe UI", 11),
                relief="flat",
                anchor="w",
                padx=25,
                cursor="hand2",
                bd=0
            )

            botao.pack(
                fill="x",
                padx=12,
                pady=4,
                ipady=10
            )

    def criar_cabecalho(self):

        cabecalho = tk.Frame(
            self.area_conteudo,
            bg="#F5F5F7"
        )
        cabecalho.pack(
            fill="x",
            padx=35,
            pady=(30, 20)
        )

        self.titulo_pagina = tk.Label(
            cabecalho,
            text="Visão geral",
            bg="#F5F5F7",
            fg="#252333",
            font=("Segoe UI", 23, "bold")
        )
        self.titulo_pagina.pack(anchor="w")

        self.descricao_pagina = tk.Label(
            cabecalho,
            text="Acompanhe seus fornecedores e orçamentos.",
            bg="#F5F5F7",
            fg="#858393",
            font=("Segoe UI", 10)
        )
        self.descricao_pagina.pack(
            anchor="w",
            pady=(5, 0)
        )

    def criar_area_telas(self):

        self.area_telas = tk.Frame(
            self.area_conteudo,
            bg="#F5F5F7"
        )
        self.area_telas.pack(
            fill="both",
            expand=True
        )

    def mudar_pagina(self, nome_pagina):

        self.titulo_pagina.config(text=nome_pagina)

        descricoes = {
            "Visão geral": "Acompanhe seus fornecedores e orçamentos.",
            "Fornecedores": "Cadastre e organize seus fornecedores.",
            "Produtos": "Gerencie os produtos que deseja comparar.",
            "Orçamentos": "Registre os preços e condições recebidos.",
            "Comparação": "Compare os custos totais dos fornecedores."
        }

        self.descricao_pagina.config(
            text=descricoes[nome_pagina]
        )

        for widget in self.area_telas.winfo_children():
            widget.destroy()

        if nome_pagina == "Visão geral":

            tela = TelaVisaoGeral(
                self.area_telas,
                self.sistema,
                lambda: self.mudar_pagina("Comparação")
            )

            tela.pack(fill="both", expand=True)

        elif nome_pagina == "Fornecedores":

            tela = TelaFornecedores(
                self.area_telas,
                self.sistema
            )

            tela.pack(fill="both", expand=True)

        elif nome_pagina == "Produtos":

            tela = TelaProdutos(
                self.area_telas,
                self.sistema
            )

            tela.pack(fill="both", expand=True)

        elif nome_pagina == "Orçamentos":

            tela = TelaOrcamentos(
                self.area_telas,
                self.sistema
            )

            tela.pack(fill="both", expand=True)

        elif nome_pagina == "Comparação":

            tela = TelaComparacao(
                self.area_telas,
                self.sistema
            )

            tela.pack(fill="both", expand=True)
