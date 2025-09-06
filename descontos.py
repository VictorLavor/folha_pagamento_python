import cadastro

def desconto_inss(salario_bruto):
    if  salario_bruto <= 1518:
        return salario_bruto * 0.075
    elif 1518.01 < salario_bruto <= 2793.88:
        return salario_bruto * 0.09
    elif 2793.89 < salario_bruto <= 4190.83:
        return salario_bruto * 0.12
    elif 4190.84 < salario_bruto < 8157.41:
        return salario_bruto * 0.14
    else:
        return 951.62

def desconto_ir(salario_bruto):
    if 2259.21 <= salario_bruto <= 2826.65:
        return salario_bruto * 0.075
    elif 2826.66 < salario_bruto <= 3751.05:
        return salario_bruto * 0.15
    elif 3751.06 < salario_bruto <= 4664.68:
        return salario_bruto * 0.225
    elif salario_bruto > 4664.68:
        return salario_bruto * 0.275
    else:
        return 0

def desconto_sindicato(salario_bruto):
    return salario_bruto * 0.05