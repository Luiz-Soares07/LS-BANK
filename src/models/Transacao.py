from datetime import datetime
from decimal import Decimal


class Transacao:

    def __init__(self, id, valor, tipo, conta, descricao):

        self.id = id
        self.data = datetime.now()
        self.valor = Decimal(str(valor))
        self.tipo = tipo
        self.conta = conta
        self.descricao = descricao