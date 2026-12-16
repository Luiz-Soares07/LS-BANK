from src.models.Cliente import Cliente
from src.models.Funcionario import Funcionario
from src.models.Conta import Conta
from src.models.Transacao import Transacao

class Banco:

    def __init__(self):

        self.nome = "LS BANK"
        self.clientes = []
        self.funcionarios = []
        self.contas = []