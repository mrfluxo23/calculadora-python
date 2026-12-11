opcao = ""
while opcao != "0":
    print("\n=== CALCULADORA ===")
    print("1 - ADIÇÃO")
    print("2 - DIVISÃO")
    print("3 - MULTIPLICAÇÃO ")
    print("4 - SUBTRAIR")
    print("0 - Sair")
    opcao = input("ESCOLHA UMA OPÇÃO:  ")
    if opcao == "1":
        num1 = float(input("Digite o primeiro valor: "))
        num2 = float(input("Digite o segundo valor: "))
        print("O resultado é", num1 + num2)
    elif opcao == "2":
        num1 = float(input("Digite o primeiro valor: "))
        num2 = float(input("Digite o segundo valor: "))
        if num2 == 0:
            print("Não é possível dividir por zero")
        else:
            print("O resultado é", num1 / num2)
    elif opcao == "3":
        num1 = float(input("Digite o primeiro valor: "))
        num2 = float(input("Digite o segundo valor: "))
        print("O resultado é", num1 * num2)
    elif opcao == "4":
        num1 = float(input("Digite o primeiro valor: "))
        num2 = float(input("Digite o segundo valor: "))
        print("O Resultado é ", num1 - num2)
    elif opcao == "0":
        print("Saindo do programa")
