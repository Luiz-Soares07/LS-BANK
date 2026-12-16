from models.Usuario import Usuario

class Funcionario(Usuario):

    def __init__(self, nome, cpf, email, telefone, matricula):

        super().__init__(nome, cpf, email, telefone)

        self.matricula = matricula