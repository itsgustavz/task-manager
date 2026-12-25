tarefas = []

while True:
    print("===== GERENCIADOR DE TAREFAS =====")
    print("1 - Adicionar tarefa")
    print("2 - Mostrar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Sua lista está vazia!")
        else:
            print("\n===== MINHAS TAREFAS =====")

            for i in range(len(tarefas)):
                print(f"{i + 1}. {tarefas[i]}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Não existem tarefas para remover!")
        else:
            print("===== MINHAS TAREFAS =====")

            for i in range(len(tarefas)):
                print(f"{i + 1}. {tarefas[i]}")

            numero = int(input("Qual tarefa deseja remover? "))

            if numero >= 1 and numero <= len(tarefas):
                tarefas.pop(numero - 1)
                print("Tarefa removida com sucesso!")
            else:
                print("Número inválido!")

    elif opcao == "4":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida!")