import sys
import os

# Garante que a raiz do projeto está no sys.path para os imports funcionarem
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

# Importa a classe principal da interface
from interface.main2 import LojaVeiculos

def main():
    app = LojaVeiculos()
    app.executar()

if __name__ == "__main__":
    main()
