def texto_obrigatorio(valor, campo):
    valor = valor.strip()

    if not valor:
        raise ValueError(f"O campo {campo} é obrigatório.")

    return valor
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def ler_dinheiro(valor, campo):
    try:
        valor = valor.strip().replace(",", ".")
        dinheiro = Decimal(valor)

        if not dinheiro.is_finite() or dinheiro <= 0:
            raise ValueError

        dinheiro = dinheiro.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        return int(dinheiro * 100)

    except (InvalidOperation, ValueError):
        raise ValueError(f"{campo} deve ser um valor maior que zero.")

from decimal import Decimal, InvalidOperation

def ler_frete(valor):
    try:
        valor = valor.strip().replace(",", ".")
        dinheiro = Decimal(valor)

        if not dinheiro.is_finite() or dinheiro < 0:
            raise ValueError

        dinheiro = dinheiro.quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP
        )

        return int(dinheiro * 100)

    except (InvalidOperation, ValueError):
        raise ValueError("O frete não pode ser negativo.")

def ler_quantidade(valor, unidade):
    try:
        quantidade = Decimal(valor.strip().replace(",", "."))

        if not quantidade.is_finite() or quantidade <= 0:
            raise ValueError

        if unidade in ("un", "caixa", "pacote"):
            if quantidade != quantidade.to_integral_value():
                raise ValueError

        elif unidade in ("kg", "L"):
            casas_decimais = max(0, -quantidade.as_tuple().exponent)

            if casas_decimais > 3:
                raise ValueError

        else:
            raise ValueError

        return quantidade

    except (InvalidOperation, ValueError):
        raise ValueError("Quantidade inválida para essa unidade.")

def ler_prazo(valor, campo):
    try:
        prazo = int(valor.strip())

        if prazo < 0:
            raise ValueError

        return prazo

    except ValueError:
        raise ValueError(f"{campo} deve ser um número inteiro igual ou maior que zero.")

def formatar_dinheiro(centavos):
    valor = Decimal(centavos) / 100
    return f"R$ {valor:.2f}".replace(".", ",")


def formatar_quantidade(quantidade, unidade):
    if unidade in ("un", "caixa", "pacote"):
        return f"{int(quantidade)} {unidade}"

    return f"{quantidade.normalize()} {unidade}"