class Veiculo:
    def __init__(self, marca, modelo, ano, preco):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def exibir_info(self):
        return f"{self.marca} {self.modelo} ({self.ano}) - R$ {self.preco:.2f}"
