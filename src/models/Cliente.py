from models.Usuario import Usuario

class Cliente(Usuario):

    def __init__(self, nome, cpf, email,telefone, id_cliente):

        super().__init__(nome, cpf, email, telefone)
        self.id_cliente = id_cliente