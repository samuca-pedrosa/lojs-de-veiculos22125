from classess.veiculo import Veiculo
class Carro(Veiculo):
    def __init__(self, marca, modelo, ano, preco, portas):
        super().__init__(marca, modelo, ano, preco)
        self.portas = portas

    def exibir_info(self):
        return super().exibir_info() + f" - {self.portas} portas"