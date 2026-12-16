class Usuario:

    def __init__(self, nome, cpf, email,telefone):

        if not nome.strip():
            raise ValueError("Nome Obrigatorio")

        if not cpf.strip():
            raise ValueError("CPF Obrigatorio")

        
        self.nome = nome
        self.cpf = cpf
        self.email = email,
        self.telefone = telefone
