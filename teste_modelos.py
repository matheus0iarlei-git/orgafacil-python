from modelos import Fornecedor, Produto, Orcamento

fornecedor = Fornecedor(1, "Distribuidora Central", "85999999999")

produto = Produto(1, "Açaí", "kg")

orcamento = Orcamento(
    id=1,
    fornecedor_id=fornecedor.id,
    produto_id=produto.id,
    preco_unitario_centavos=1299,
    frete_centavos=5000,
    prazo_entrega_dias=3,
    prazo_pagamento_dias=30,
    data_registro="2026-12-04"
)

print("FORNECEDOR:", fornecedor.nome)
print("PRODUTO:", produto.nome)
print("UNIDADE:", produto.unidade)
print("PREÇO:", orcamento.preco_unitario_centavos)

total = orcamento.calcular_total(2)

print("TOTAL:", total)