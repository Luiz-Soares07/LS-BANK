from decimal import Decimal

class Conta:

    def __init__(self, agencia, conta, numero, titular):

        self.agencia = agencia
        self.conta = conta
        self.numero = numero
        self.titular = titular

        self.saldo = Decimal("0.00")


        def depositar(self, valor):

            valor = Decimal(str(valor)).quantize(Decimal("0.01"))

            if valor <= 0:
                raise ValueError("Valor Invalido!")

            self.saldo += valor

        def sacar(self, valor):

            valor = Decimal(str(valor)).quantize(Decimal("0.01"))            

            if valor <= 0:
                raise ValueError("Valor Invalido!")

            if valor > self.saldo:
                raise ValueError("Saldo Insuficiente!")

            self.saldo -= valor