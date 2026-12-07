from sistema import SistemaOrcamentos

sistema = SistemaOrcamentos()

orcamento = sistema.adicionar_orcamento(
    fornecedor_id=1,
    produto_id=1,
    preco_unitario="15,00",
    frete="5,00",
    prazo_entrega=5,
    prazo_pagamento=10,
    substituir=True
)

print("ORÇAMENTO ATUALIZADO:")
print(orcamento)