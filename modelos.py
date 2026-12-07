from decimal import Decimal, ROUND_HALF_UP
from dataclasses import dataclass


@dataclass
class Fornecedor:
    id: int
    nome: str
    telefone: str = ""


@dataclass
class Produto:
    id: int
    nome: str
    unidade: str


@dataclass
class Orcamento:
    id: int
    fornecedor_id: int
    produto_id: int
    preco_unitario_centavos: int
    frete_centavos: int
    prazo_entrega_dias: int
    prazo_pagamento_dias: int
    data_registro: str
    def calcular_total(self, quantidade):
        preco = Decimal(self.preco_unitario_centavos)
        qtd = Decimal(str(quantidade))

        subtotal = preco * qtd

        subtotal = subtotal.quantize(
            Decimal("1"),
            rounding=ROUND_HALF_UP
        )

        return int(subtotal) + self.frete_centavos