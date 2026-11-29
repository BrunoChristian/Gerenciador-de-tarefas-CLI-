tarefas = []
tarefas_con = []

def adcionar():
    tarefa = input("Digite uma tarefa: ")    
    tarefas.append(tarefa)

def lista_tarefas():  
    print("\nTarefas:\n")
    for indice, tarefa in enumerate(tarefas, start=1):
        print(indice,"-" ,tarefa)
    print("\nTarefas concluídas:\n")
    for indice, tarefa in enumerate(tarefas_con, start=1):
        print(indice,"-", tarefa, "[X]")

def remover():
    try:
        num_excluir = int(input("Digite o número da tarefa que deseja excluir: "))
        posicao = num_excluir - 1
        if posicao >= 0 and posicao <= len(tarefas) - 1:
            tarefas.pop(posicao)
        else:
            print("Digite um número válido. ")
    except ValueError:
        print("Digite apenas números.")

def concluir():
    try:
        conclu_taref = int(input("Digite o número da tarefa que deseja concluir: "))
        conclu_taref = conclu_taref - 1
        if conclu_taref >= 0 and conclu_taref <= len(tarefas) - 1:
            removida = tarefas.pop(conclu_taref)
            tarefas_con.append(removida)
        else:
            print("Digite um número válido. ")
    except ValueError:
        print("Digite apenas números.")

while True:

    print("\n====Lista de Tarefas====\n")
    print("Selecione")

    ad_tarefa = input(" 1 - Adicionar tarefa\n 2 - Listar tarefas\n 3 - Concluir tarefa\n 4 - Remover tarefa\n 0 - Sair\n \n Escolha : ")

    if ad_tarefa == "1":
        adcionar()
    elif ad_tarefa == "2":
        lista_tarefas()
    elif ad_tarefa == "3":
        concluir()
    elif ad_tarefa == "4":
        remover()
    elif ad_tarefa == "0":
        break 
    else:
        print("Digite um número válido. ")

