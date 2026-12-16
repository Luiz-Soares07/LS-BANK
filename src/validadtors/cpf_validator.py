
def cpf_validator(cpf):

    cpf = str(cpf)
    cpf = cpf.replace(".", "").replace("-", "").replace(" ", "")

    if len(cpf) != 11:
        raise ValueError("CPF deve conter exatamente 11 dígitos!")

    if not cpf.isdigit():
        raise ValueError("CPF deve conter apenas números!")

    if cpf == cpf[0] * 11:
        raise ValueError("CPF inválido!")

    indice = 10
    cpf_verificado = []
    resultado = 0

    for digito in cpf[:9]:

        num = int(digito)
        parametro = num * indice

        resultado += parametro
        indice -= 1

        cpf_verificado.append(digito)

    resto = resultado % 11

    if resto <= 1:
        primeiro_digito = 0
    else:
        primeiro_digito = 11 - resto

    cpf_verificado.append(str(primeiro_digito))

    indice = 11
    resultado = 0

    for digito in cpf_verificado:

        num = int(digito)
        parametro = num * indice

        resultado += parametro
        indice -= 1

    resto = resultado % 11

    if resto <= 1:
        segundo_digito = 0
    else:
        segundo_digito = 11 - resto

    cpf_verificado.append(str(segundo_digito))

    cpf_verificado = "".join(cpf_verificado)

    if cpf == cpf_verificado:
        return True

    raise ValueError("CPF não é válido!")
