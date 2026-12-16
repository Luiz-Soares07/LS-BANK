from src.models.Cliente import Cliente
from src.models.Funcionario import Funcionario
from src.models.Conta import Conta
from src.models.Transacao import Transacao

class Banco:

    NOME = "LS BANK"

    def __init__(self):

        self.clientes = []
        self.funcionarios = []
        self.contas = []   
        self.proximo_id = 1 


    def cadastrar_cliente(self, nome, cpf, email, telefone):

        cpf = cpf.strip()

        if self.buscar_cliente_por_cpf(cpf):
            raise ValueError("Já existe um cliente com esse CPF.")

        cliente = Cliente(
            self.proximo_id,
            nome,
            cpf,
            email,
            telefone,
        )

        self.clientes.append(cliente)

        self.proximo_id += 1

        return cliente