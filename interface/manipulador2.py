from classess.veiculo import Veiculo
from classess.carro import Carro
from classess.moto import Moto
from classess.caminhao import Caminhao

def ler_veiculo(nome, mode):
    """Função auxiliar para abrir o arquivo de dados."""
    return open(nome, mode, encoding="utf-8")

def adicionar_veiculo(veiculo):
    """Adiciona um novo veículo ao arquivo dados.txt."""
    try:
        with ler_veiculo("dados.txt", "a+") as arquivo:
            tipo = type(veiculo).__name__ # Obtém o nome da classe do veículo

            # Formata a linha de acordo com o tipo de veículo
            if tipo == 'Caminhao':
                linha = f"{veiculo.marca};{veiculo.modelo};{veiculo.ano};{veiculo.preco};;;{veiculo.carga_max};{tipo}"
            elif tipo == 'Carro':
               linha = f"{veiculo.marca};{veiculo.modelo};{veiculo.ano};{veiculo.preco};{veiculo.portas};;;{tipo}"
            elif tipo == 'Moto':
                linha = f"{veiculo.marca};{veiculo.modelo};{veiculo.ano};{veiculo.preco};;{veiculo.cilindradas};;{tipo}"
            else:
                raise ValueError("Tipo de veículo desconhecido")
            arquivo.write(linha + "\n")
        return True
    except Exception as e:
        print(f"Erro ao adicionar veículo: {e}")
        return False

# --- NOVA FUNÇÃO ESSENCIAL: Carrega todos os veículos do arquivo ---
def carregar_veiculos():
    """Carrega todos os veículos do arquivo dados.txt e os retorna como uma lista de objetos."""
    veiculos_carregados = []
    try:
        with ler_veiculo("dados.txt", "w+") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(';')
                # Garante que a linha tem o número esperado de partes
                if len(partes) == 8:
                    marca = partes[0]
                    modelo = partes[1]
                    ano = int(partes[2])
                    preco = float(partes[3])
                    tipo = partes[7] # O tipo do veículo está na última posição

                    # Instancia o objeto correto com base no tipo
                    if tipo == 'Carro':
                        portas = int(partes[4])
                        veiculos_carregados.append(Carro(marca, modelo, ano, preco, portas))
                    elif tipo == 'Moto':
                        cilindradas = int(partes[5])
                        veiculos_carregados.append(Moto(marca, modelo, ano, preco, cilindradas))
                    elif tipo == 'Caminhao':
                        carga_max = float(partes[6])
                        veiculos_carregados.append(Caminhao(marca, modelo, ano, preco, carga_max))
    except FileNotFoundError:
        # Se o arquivo não existir, retorna uma lista vazia (primeira execução)
        print("Arquivo dados.txt não encontrado. Iniciando com estoque vazio.")
    except Exception as e:
        print(f"Erro ao carregar veículos: {e}")
    return veiculos_carregados

# --- FUNÇÃO MODIFICADA: Atualiza um veículo no arquivo ---
def atualiza_veiculo(veiculo_original, veiculo_atualizado):
    """
    Atualiza um veículo no arquivo dados.txt.
    Identifica o veículo pela marca e modelo do veiculo_original
    e o substitui pelas informações do veiculo_atualizado.
    """
    try:
        atualizou_veiculo = False
        with ler_veiculo("dados.txt", "r") as arquivo:
            linhas = arquivo.readlines() # Lê todas as linhas

        with ler_veiculo("dados.txt", "w") as arquivo: # Abre para escrita para sobrescrever
            for linha in linhas:
                linha_splitted = linha.strip().split(";")

                # CORREÇÃO: Identifica o veículo a ser atualizado pela marca E modelo
                # Garante que a linha tem pelo menos 2 partes para evitar IndexError
                if (len(linha_splitted) >= 2 and
                    linha_splitted[0] == veiculo_original.marca and
                    linha_splitted[1] == veiculo_original.modelo and
                    not atualizou_veiculo): # Garante que apenas a primeira ocorrência seja atualizada
                    
                    tipo = type(veiculo_atualizado).__name__
                    if tipo == 'Caminhao':
                        nova_linha = f"{veiculo_atualizado.marca};{veiculo_atualizado.modelo};{veiculo_atualizado.ano};{veiculo_atualizado.preco};;;{veiculo_atualizado.carga_max};{tipo}\n"
                    elif tipo == 'Carro':
                        nova_linha = f"{veiculo_atualizado.marca};{veiculo_atualizado.modelo};{veiculo_atualizado.ano};{veiculo_atualizado.preco};{veiculo_atualizado.portas};;;{tipo}\n"
                    elif tipo == 'Moto':
                        nova_linha = f"{veiculo_atualizado.marca};{veiculo_atualizado.modelo};{veiculo_atualizado.ano};{veiculo_atualizado.preco};;{veiculo_atualizado.cilindradas};;{tipo}\n"
                    else:
                        nova_linha = linha # Se o tipo for desconhecido, mantém a linha original
                    arquivo.write(nova_linha)
                    atualizou_veiculo = True # Marca que a atualização foi feita
                else:
                    arquivo.write(linha) # Escreve a linha original se não for o veículo a ser atualizado
        return atualizou_veiculo
    except Exception as e:
        print(f"Erro ao atualizar veículo: {e}")
        return False

# --- FUNÇÃO MODIFICADA: Remove um veículo do arquivo ---
def remover_veiculo(veiculo_a_remover):
    """
    Remove um veículo específico do arquivo dados.txt.
    Identifica o veículo pela marca e modelo do objeto veiculo_a_remover.
    """
    try:
        with ler_veiculo("dados.txt", "r") as arquivo:
            linhas = arquivo.readlines()

        novas_linhas = []
        removido = False # Flag para garantir que apenas uma ocorrência seja removida
        for linha in linhas:
            linha_splitted = linha.strip().split(";")
            # CORREÇÃO: Remove pela marca E modelo para ser mais específico
            # Garante que a linha tem pelo menos 2 partes para evitar IndexError
            if (len(linha_splitted) >= 2 and
                linha_splitted[0] == veiculo_a_remover.marca and
                linha_splitted[1] == veiculo_a_remover.modelo and
                not removido): # Remove apenas a primeira ocorrência que corresponder
                removido = True
            else:
                novas_linhas.append(linha) # Adiciona a linha se não for a que queremos remover

        if not removido:
            return False  # Nada foi removido (veículo não encontrado ou já removido)
        else:
            with ler_veiculo("dados.txt", "w") as arquivo:
                arquivo.writelines(novas_linhas) # Sobrescreve o arquivo com as linhas restantes
            return True
    except Exception as e:
        print(f"Erro ao remover veículo: {e}")
        return False

# A função buscar_veiculo original não é usada pelas operações de CRUD da interface
# e pode ser mantida ou removida se não tiver outra finalidade.
# def buscar_veiculo(veiculo_nome):
#     try:
#         with ler_veiculo("dados.txt", "r") as transporte:
#             for linha in transporte:
#                 linhaSplitted = linha.strip().split(';')
#                 if linhaSplitted[0] == veiculo_nome:
#                     return linha
#         return None
#     except Exception as e:
#         print(f"Erro ao buscar veículo: {e}")
#         return None

