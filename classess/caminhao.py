from classess.veiculo import Veiculo

class Caminhao(Veiculo):
    def __init__(self, marca, modelo, ano, preco, carga_max):
        super().__init__(marca, modelo, ano, preco)
        self.carga_max = carga_max

    def exibir_info(self):
        return super().exibir_info() + f" - Carga Máx: {self.carga_max}kg"
