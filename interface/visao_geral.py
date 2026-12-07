
import tkinter as tk


class TelaVisaoGeral(tk.Frame):

    def __init__(self, parent, sistema, abrir_comparacao):
        super().__init__(parent, bg="#F5F5F7")

        self.sistema = sistema
        self.abrir_comparacao = abrir_comparacao

        self.criar_interface()

    def criar_interface(self):

        fornecedores = self.sistema.listar_fornecedores()
        produtos = self.sistema.listar_produtos()
        orcamentos = self.sistema.listar_orcamentos()

        # Indicadores
        indicadores = tk.Frame(self, bg="#F5F5F7")
        indicadores.pack(fill="x", padx=35, pady=10)

        dados = [
            ("Fornecedores", len(fornecedores)),
            ("Produtos", len(produtos)),
            ("Orçamentos", len(orcamentos))
        ]

        for titulo, quantidade in dados:

            card = tk.Frame(
                indicadores,
                bg="#FFFFFF",
                padx=20,
                pady=20
            )
            card.pack(side="left", fill="both", expand=True, padx=5)

            tk.Label(
                card,
                text=titulo,
                bg="#FFFFFF",
                fg="#858393",
                font=("Segoe UI", 10)
            ).pack(anchor="w")

            tk.Label(
                card,
                text=str(quantidade),
                bg="#FFFFFF",
                fg="#29243D",
                font=("Segoe UI", 25, "bold")
            ).pack(anchor="w", pady=(8, 0))

        # Últimos orçamentos
        area = tk.Frame(
            self,
            bg="#FFFFFF",
            padx=22,
            pady=20
        )
        area.pack(fill="both", expand=True, padx=40, pady=20)

        tk.Label(
            area,
            text="Últimos orçamentos",
            bg="#FFFFFF",
            fg="#252333",
            font=("Segoe UI", 14, "bold")
        ).pack(anchor="w", pady=(0, 15))

        ultimos = sorted(
            orcamentos,
            key=lambda item: item["id"],
            reverse=True
        )[:5]

        if not ultimos:

            tk.Label(
                area,
                text="Nenhum orçamento registrado.",
                bg="#FFFFFF",
                fg="#858393",
                font=("Segoe UI", 10)
            ).pack(anchor="w")

        for orcamento in ultimos:

            fornecedor = self.sistema.buscar_fornecedor(
                orcamento["fornecedor_id"]
            )

            produto = self.sistema.buscar_produto(
                orcamento["produto_id"]
            )

            tk.Label(
                area,
                text=(
                    f"{produto['nome']} — "
                    f"{fornecedor['nome']} — "
                    f"{orcamento['data_registro']}"
                ),
                bg="#FFFFFF",
                fg="#555366",
                font=("Segoe UI", 10)
            ).pack(anchor="w", pady=7)

        # Botão de comparação
        tk.Button(
            self,
            text="Comparar orçamentos",
            command=self.abrir_comparacao,
            bg="#6C55B5",
            fg="#FFFFFF",
            activebackground="#57439B",
            activeforeground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=12
        ).pack(anchor="w", padx=40, pady=(0, 20))
