import cadastro

def desconto_inss(salario_bruto):
    return salario_bruto * 0.08

def desconto_ir(salario_bruto):
    if 2259.21 <= salario_bruto <= 2826.65:
        return salario_bruto * 0.075
    elif 2826.65 < salario_bruto <= 3751.05:
        return salario_bruto * 0.15
    elif 3751.05 < salario_bruto <= 4664.68:
        return salario_bruto * 0.225
    elif salario_bruto > 4664.68:
        return salario_bruto * 0.275
    else:
        return 0

def desconto_sindicato(salario_bruto):
    return salario_bruto * 0.05