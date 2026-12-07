import json
from pathlib import Path


class ErroDeDados(Exception):
    pass


class RepositorioJSON:

    def __init__(self):
        self.pasta_dados = Path(__file__).parent / "dados"

        self.pasta_dados.mkdir(exist_ok=True)

        self.arquivos = {
            "fornecedores": self.pasta_dados / "fornecedores.json",
            "produtos": self.pasta_dados / "produtos.json",
            "orcamentos": self.pasta_dados / "orcamentos.json"
        }

    def carregar(self, nome):
        if nome not in self.arquivos:
            raise ValueError("Tipo de arquivo inválido.")

        caminho = self.arquivos[nome]

        if not caminho.exists():
            return []

        try:
            with caminho.open("r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

            if not isinstance(dados, list):
                raise ErroDeDados(
                    f"O arquivo {nome}.json possui formato inválido."
                )

            return dados

        except (json.JSONDecodeError, UnicodeDecodeError) as erro:
            raise ErroDeDados(
                f"Não foi possível ler {nome}.json. Os dados estão corrompidos."
            ) from erro

    def salvar(self, nome, dados):
        if nome not in self.arquivos:
            raise ValueError("Tipo de arquivo inválido.")

        if not isinstance(dados, list):
            raise ValueError("Os dados precisam estar em uma lista.")

        caminho = self.arquivos[nome]

        # Verifica se o arquivo atual pode ser lido
        if caminho.exists():
            self.carregar(nome)

        temporario = caminho.with_suffix(".tmp")

        try:
            with temporario.open("w", encoding="utf-8") as arquivo:
                json.dump(
                    dados,
                    arquivo,
                    ensure_ascii=False,
                    indent=4
                )

            temporario.replace(caminho)

        except OSError as erro:
            if temporario.exists():
                temporario.unlink()

            raise ErroDeDados(
                f"Não foi possível salvar {nome}.json."
            ) from erro