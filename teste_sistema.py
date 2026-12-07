from sistema import SistemaOrcamentos
from validacoes import formatar_dinheiro

sistema = SistemaOrcamentos()

resultado = sistema.comparar_orcamentos(
    produto_id=1,
    quantidade="2"
)

for opcao in resultado:
    print("FORNECEDOR:", opcao["fornecedor"])
    print("TOTAL:", formatar_dinheiro(
        opcao["total_centavos"]
    ))

    if opcao.get("menor_custo"):
        print(">>> MENOR CUSTO <<<")

    print("-" * 30)