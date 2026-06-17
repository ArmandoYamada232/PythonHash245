from DesafioEncapsulamentoPython.DesafioHash004Remake.credencial import Credencial
from rich import inspect


def main():
    senha = Credencial()
    senha.senha = 'teste123'
    senha.validarsenha = 'teste123'
    inspect(senha, methods=True, private=True)





if __name__ == '__main__':
    main()