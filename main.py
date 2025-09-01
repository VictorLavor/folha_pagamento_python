import descontos
import cadastro

# Lista de funcionários
lista_funcionario = []

# Loop principal
while True:
    print("\nMenu:")
    print("1 - Cadastrar")
    print("2 - Alterar")
    print("3 - Excluir")
    print("4 - Lista Funcionários Cadastrados")
    print("5 - Sair")

    opcao = input("Digite a opção: ").strip()
    if not opcao:
        print("Campo vazio, preencha novamente.")
        continue

    if opcao == "1":
        # Função para cadastro
        funcionario = cadastro.cadastro_funcionario()
        lista_funcionario.append(funcionario)
    elif opcao == "2":
        cadastro.alterar_funcionario(lista_funcionario)
    elif opcao == "3":
        cadastro.excluir_funcionario(lista_funcionario)
    elif opcao == "4":
        cadastro.listar_funcionarios(lista_funcionario)
    elif opcao == "5":
        break
    else:
        print("Opção inválida!")
        

# Mostrar resultados
print("\n--- Funcionários Cadastrados ---")
for f in lista_funcionario:
    print("\nFolha de Pagamento")
    print(f"Nome Funcionário: {f['nome']}")
    print(f"Salário Bruto: R${f['salario_bruto']:.2f}")
    print(f"Desconto IR: {'ISENTO' if f['IR']==0 else f'R${f['IR']:.2f}'}")
    print(f"Desconto INSS: R${f['INSS']:.2f}")
    print(f"Desconto Sindicato: R${f['sindicato']:.2f}")
    print(f"Salário Líquido: R${f['salario_liquido']:.2f}")
