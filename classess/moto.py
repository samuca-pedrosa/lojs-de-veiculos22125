from classess.veiculo import Veiculo

class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, preco, cilindradas):
        super().__init__(marca, modelo, ano, preco)
        self.cilindradas = cilindradas

    def exibir_info(self):
        return super().exibir_info() + f" - {self.cilindradas}cc"