from decimal import Decimal
from validacoes import texto_obrigatorio, ler_dinheiro

nome = texto_obrigatorio("  Distribuidora Central  ", "Nome")
print(nome)

preco = ler_dinheiro("12,50", "Preço")
print("PREÇO EM CENTAVOS:", preco)

from validacoes import ler_quantidade

quantidade = ler_quantidade("1,500", "kg")

print("QUANTIDADE:", quantidade)
from validacoes import ler_prazo

prazo = ler_prazo("7", "Prazo de entrega")

print("PRAZO:", prazo)

from validacoes import formatar_dinheiro, formatar_quantidade

print("DINHEIRO:", formatar_dinheiro(1299))
print("QUANTIDADE FORMATADA:", formatar_quantidade(Decimal("1.500"), "kg"))