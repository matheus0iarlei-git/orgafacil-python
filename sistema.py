from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from modelos import Fornecedor, Produto, Orcamento
from repositorio import RepositorioJSON
from validacoes import (
    texto_obrigatorio,
    ler_dinheiro,
    ler_prazo

)
from modelos import Fornecedor, Produto, Orcamento
from repositorio import RepositorioJSON
from validacoes import texto_obrigatorio
from validacoes import (
    texto_obrigatorio,
    ler_dinheiro,
    ler_frete,
    ler_prazo
)


class SistemaOrcamentos:

    def __init__(self):
        self.repositorio = RepositorioJSON()

        self.fornecedores = self.repositorio.carregar("fornecedores")
        self.produtos = self.repositorio.carregar("produtos")
        self.orcamentos = self.repositorio.carregar("orcamentos")

    def adicionar_fornecedor(self, nome, telefone=""):
        nome = texto_obrigatorio(nome, "Nome do fornecedor")
        telefone = telefone.strip()

        for fornecedor in self.fornecedores:
            if fornecedor["nome"].lower() == nome.lower():
                raise ValueError("Esse fornecedor já está cadastrado.")

        novo_id = max(
            (f["id"] for f in self.fornecedores),
            default=0
        ) + 1

        fornecedor = Fornecedor(
            id=novo_id,
            nome=nome,
            telefone=telefone
        )

        self.fornecedores.append({
            "id": fornecedor.id,
            "nome": fornecedor.nome,
            "telefone": fornecedor.telefone
        })

        self.repositorio.salvar("fornecedores", self.fornecedores)

        return fornecedor
      
    def listar_fornecedores(self):
        return sorted(
            self.fornecedores,
            key=lambda fornecedor: fornecedor["nome"].lower()
        )
      
    def adicionar_produto(self, nome, unidade):
        nome = texto_obrigatorio(nome, "Nome do produto")

        unidades_validas = ("un", "caixa", "pacote", "kg", "L")

        if unidade not in unidades_validas:
            raise ValueError("Unidade inválida.")

        for produto in self.produtos:
            if produto["nome"].lower() == nome.lower():
                raise ValueError("Esse produto já está cadastrado.")

        novo_id = max(
            (p["id"] for p in self.produtos),
            default=0
        ) + 1

        produto = Produto(
            id=novo_id,
            nome=nome,
            unidade=unidade
        )

        self.produtos.append({
            "id": produto.id,
            "nome": produto.nome,
            "unidade": produto.unidade
        })

        self.repositorio.salvar("produtos", self.produtos)

        return produto

    def listar_produtos(self):
        return sorted(
            self.produtos,
            key=lambda produto: produto["nome"].lower()
        )
    
    def buscar_fornecedor(self, fornecedor_id):
        for fornecedor in self.fornecedores:
            if fornecedor["id"] == fornecedor_id:
                return fornecedor

        raise ValueError("Fornecedor não encontrado.")

    def buscar_produto(self, produto_id):
        for produto in self.produtos:
            if produto["id"] == produto_id:
                return produto

        raise ValueError("Produto não encontrado.")
    def adicionar_orcamento(
        self,
        fornecedor_id,
        produto_id,
        preco_unitario,
        frete,
        prazo_entrega,
        prazo_pagamento,
        substituir=False
    ):
        self.buscar_fornecedor(fornecedor_id)
        self.buscar_produto(produto_id)

        preco_centavos = ler_dinheiro(
            str(preco_unitario),
            "Preço unitário"
        )
        frete_centavos = ler_frete(str(frete))

        prazo_entrega = ler_prazo(
            str(prazo_entrega),
            "Prazo de entrega"
        )

        prazo_pagamento = ler_prazo(
            str(prazo_pagamento),
            "Prazo de pagamento"
        )

        existente = None

        for orcamento in self.orcamentos:
            if (
                orcamento["fornecedor_id"] == fornecedor_id
                and orcamento["produto_id"] == produto_id
            ):
                existente = orcamento
                break

        if existente and not substituir:
            raise ValueError(
                "Já existe um orçamento desse fornecedor para esse produto."
            )

        novo_id = (
            max(
                (o["id"] for o in self.orcamentos),
                default=0
            ) + 1
        )

        dados = {
            "id": novo_id,
            "fornecedor_id": fornecedor_id,
            "produto_id": produto_id,
            "preco_unitario_centavos": preco_centavos,
            "frete_centavos": frete_centavos,
            "prazo_entrega_dias": prazo_entrega,
            "prazo_pagamento_dias": prazo_pagamento,
            "data_registro": date.today().isoformat()
        }

        if existente:
            dados["id"] = existente["id"]
            self.orcamentos.remove(existente)

        self.orcamentos.append(dados)
        self.repositorio.salvar("orcamentos", self.orcamentos)

        return dados
    
    def listar_orcamentos(self):
        return self.orcamentos
    def buscar_orcamentos_por_produto(self, produto_id):
        self.buscar_produto(produto_id)

        return [
            orcamento
            for orcamento in self.orcamentos
            if orcamento["produto_id"] == produto_id
        ]
        
    def calcular_custo_total(self, orcamento, quantidade):
        preco = Decimal(
            orcamento["preco_unitario_centavos"]
        )

        qtd = Decimal(str(quantidade))

        subtotal = preco * qtd

        subtotal = subtotal.quantize(
            Decimal("1"),
            rounding= ROUND_HALF_UP
        )

        return int(subtotal) + orcamento["frete_centavos"]
    
    def ordenar_por_custo(self, orcamentos, quantidade):
        return sorted(
            orcamentos,
            key=lambda orcamento: self.calcular_custo_total(
                orcamento,
                quantidade
            )
        )
    def comparar_orcamentos(self, produto_id, quantidade):
        self.buscar_produto(produto_id)

        orcamentos = self.buscar_orcamentos_por_produto(
            produto_id
        )

        if not orcamentos:
            raise ValueError(
                "Não existem orçamentos para esse produto."
            )

        ordenados = self.ordenar_por_custo(
            orcamentos,
            quantidade
        )

        resultado = []

        for orcamento in ordenados:
            fornecedor = self.buscar_fornecedor(
                orcamento["fornecedor_id"]
            )

            total = self.calcular_custo_total(
                orcamento,
                quantidade
            )

            resultado.append({
                "fornecedor": fornecedor["nome"],
                "preco_unitario_centavos": orcamento[
                    "preco_unitario_centavos"
                ],
                "frete_centavos": orcamento["frete_centavos"],
                "total_centavos": total,
                "prazo_entrega_dias": orcamento[
                    "prazo_entrega_dias"
                ],
                "prazo_pagamento_dias": orcamento[
                    "prazo_pagamento_dias"
                ]
            })

        resultado[0]["menor_custo"] = True

        return resultado