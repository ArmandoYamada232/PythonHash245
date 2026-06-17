import hashlib


class Credencial:
    def __init__(self, senha=None, hash_armazenado=None):
        self.__senha = senha
        self.__hash_armazenado = hash_armazenado

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, senha_add):
        self.__senha = senha_add
        self.__hash_armazenado = hashlib.sha256(senha_add.encode()).hexdigest()

    @property
    def validarsenha(self):
        return self.__hash_armazenado

    @validarsenha.setter
    def validarsenha(self, login):
        login = hashlib.sha256(login.encode()).hexdigest()
        if self.__hash_armazenado == login:
            print('Senha correta')
        else:
            raise ValueError('Senha incorreta')


