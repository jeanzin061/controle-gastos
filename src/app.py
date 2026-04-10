from gastos import adicionar, listar, total

while True:
    print("\n1 - Adicionar gasto")
    print("2 - Listar gastos")
    print("3 - Total")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        valor = float(input("Valor: "))
        desc = input("Descrição: ")
        adicionar(valor, desc)

    elif opcao == "2":
        for g in listar():
            print(g)

    elif opcao == "3":
        print("Total:", total())

    elif opcao == "4":
        break