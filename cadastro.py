import descontos

#Cadastrando os funcionários
import descontos  # garanta que esteja no topo do arquivo

def cadastro_funcionario():
    # Nome do funcionário
    while True:
        nome = input("Digite o nome do funcionário: ").strip()
        if not nome:
            print("Campo vazio, preencha novamente.")
            continue
        if nome.replace(" ", "").isalpha():  # aceita letras e espaços
            break
        else:
            print("O nome não pode conter números. Tente novamente.")

    # Valor da hora trabalhada (float, aceita vírgula)
    while True:
        valor_str = input("Digite o valor da hora trabalhada: ").strip().replace(",", ".")
        try:
            valor = float(valor_str)
            if valor <= 0:
                print("O valor da hora deve ser maior que zero. Tente novamente.")
                continue
            break
        except ValueError:
            print("Digite apenas números válidos. Exemplo: 25 ou 25,50")

    # Quantidade de horas trabalhadas (inteiro)
    while True:
        horas_str = input("Digite a quantidade de horas trabalhadas no mês: ").strip()
        if not horas_str.isdigit():
            print("Digite apenas números inteiros positivos. Tente novamente.")
            continue
        horas_trabalhadas = int(horas_str)
        if horas_trabalhadas <= 0:
            print("A quantidade de horas deve ser maior que zero. Tente novamente.")
            continue
        break

    # Cálculos
    salario_bruto = valor * horas_trabalhadas
    ir = descontos.desconto_ir(salario_bruto)
    inss = descontos.desconto_inss(salario_bruto)
    sindicato = descontos.desconto_sindicato(salario_bruto)
    salario_liquido = salario_bruto - (ir + inss + sindicato)

    # Retorno consolidado
    return {
        "nome": nome,
        "valor_hora": valor,
        "horas": horas_trabalhadas,
        "salario_bruto": salario_bruto,
        "IR": ir,
        "INSS": inss,
        "sindicato": sindicato,
        "salario_liquido": salario_liquido
    }


#Listando os funcionários cadastrados
def listar_funcionarios(lista):
    if not lista: #se não houver nenhum funcionário cadastrado
        print('\nNenhum funcionário cadastrado.')
        return
    
    print("\n--- Funcionários Cadastrados ---")
    
    for i, f in enumerate(lista):
            print(f"[{i}] {f['nome']} - Salário Bruto: R$ {f['salario_bruto']:.2f}")

#Excluindo um funcionário
def excluir_funcionario(lista):
    if not lista: #se não houver nenhum funcionário cadastrado
        print("\nNenhum funcionários cadastrado.")
        return
    
    while True: #criando uma condicional para escolher o indice ou cancelar a opção
        listar_funcionarios(lista)
        print("\nDigite o índice do funcionário que deseja excluir.")
        print("Ou digite C para cancelar.")
        entrada = input("Índice/C: ").strip().lower()
        
        if entrada in ("c","q",""):
            print("\nExclusão cancelada.")
            return #volta ao menu principal
        try:
            indice = int(entrada)
            if indice < 0 or indice >= len(lista):
                print("\nÍndice fora do intervalor. Tente novamente.")
                continue

            excluido = lista.pop(indice)
            print(f"\nFuncionário {excluido['nome']} excluído com sucesso!")
            return #sai da função após excluir (volta ao menu)
        except ValueError:
            print('\nÍndice inválido. Digite um número inteiro ou C para cancelar.')
            continue

#função para padronizar a leitura de valores numéricos
def _ler_float(msg, minimo=None):
    while True:
        s = input(msg).strip().replace(",", ".")
        if s == "":
            return None  # permite cancelar em chamadas onde for opcional
        try:
            v = float(s)
            if minimo is not None and v < minimo:
                print(f"Valor deve ser >= {minimo}.")
                continue
            return v
        except ValueError:
            print("Valor inválido, tente novamente.")


# Função para alterar funcionário
def alterar_funcionario(lista):
    if not lista: #se não houver nenhum funcionário cadastrado
        print("\nNenhum funcionários cadastrado.")
        return
    
    while True: #criando uma condicional para escolher o indice ou cancelar a opção
        listar_funcionarios(lista)
        print("\nDigite o índice do funcionário que deseja ALTERAR (ou digite C para cancelar).")
        entrada = input("Índice/C: ").strip().lower()
        
        if entrada in ("c","q",""):
            print("\nAlteração cancelada.")
            return #volta ao menu principal
        try:
            indice = int(entrada)
            if indice < 0 or indice >= len(lista):
                print("\nÍndice fora do intervalor. Tente novamente.")
                continue
        except ValueError:
            print('\nÍndice inválido. Digite um número inteiro ou C para cancelar.')
            continue

        f = lista[indice]
        
        # Garantir que os campos base existam(casos cadastros antigos não tenham)
        if "valor_hora" not in f or "horas" not in f:
            print("\nNão há registros, informe valores atuais para prosseguir.")
            f["valor_hora"] = _ler_float('Valor da hora atual: R$ ', minimo=0) or 0.0
            f["horas"] = _ler_float("Horas atuais no mês: ", minimo=0) or 0.0

        print(f"\nSelecionado: {f['nome']}")
        print(f"Valor Hora Atual: R${f['valor_hora']:.2f} , Horas Atuais: {f['horas']}")
        # 5) menu de alteração
        print("\nO que deseja alterar?")
        print("1 - Valor da hora")
        print("2 - Horas trabalhadas")
        print("3 - Ambos")
        print("4 - Cancelar")
        opc = input("Opção: ").strip()

        if opc == "4":
            print("Alteração Cancelada")
            return
        
        novo_valor = f['valor_hora']
        novas_horas = f['horas']

        if opc == "1":
            v = _ler_float("Novo valor da hora (Enter para cancelar): R$ ", minimo=0)
            if v is None:
                print("Alteração cancelada.")
                return
            novo_valor = v
        elif opc == "2":
            h = _ler_float("Nova quantidade de horas (Enter para cancelar): ", minimo=0)
            if h is None:
                print("Alteração cancelada.")
                return
            novas_horas = h
        elif opc == "3":
            v = _ler_float("Novo valor da hora (Enter para cancelar): R$ ", minimo=0)
            if v is None:
                print("Alteração cancelada.")
                return
            h = _ler_float("Nova quantidade de horas (Enter para cancelar): ", minimo=0)
            if h is None:
                print("Alteração cancelada.")
                return
            novo_valor, novas_horas = v, h
        else:
            print("Opção inválida.")
            continue

        #Recalculando folha
        salario_bruto = novo_valor*novas_horas
        ir = descontos.desconto_ir(salario_bruto)
        inss = descontos.desconto_inss(salario_bruto)
        sindicato = descontos.desconto_sindicato(salario_bruto)
        salario_liquido = salario_bruto - (ir+inss+sindicato)

        #atualizar registro
        f.update({
            "valor_hora":novo_valor,
            "horas":novas_horas,
            "salario_bruto":salario_bruto,
            "IR":ir,
            "INSS":inss,
            "sindicato":sindicato,
            "salario_liquido":salario_liquido
        })

        print("\nDados atualizados com sucesso!")
        print(f"Bruto: R${salario_bruto:.2f} | IR: R${ir:.2f} | INSS: R${inss:.2f} | Sindicato: R${sindicato:.2f} | Líquido: R${salario_liquido:.2f}")
        return  # volta ao menu após concluir uma alteração