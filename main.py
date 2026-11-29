tarefas = []
tarefas_con = []

def adcionar():
    tarefa = input("Digite uma tarefa: ")    
    tarefas.append(tarefa)

def remover():
    num_excluir = int(input("Digite o número da tarefa que deseja excluir: "))
    posicao = num_excluir - 1
    if posicao >= 0 and posicao <= len(tarefas) - 1:
        tarefas.pop(posicao)
    else:
        print("Digite um número válido. ")

def concluir():
    conclu_taref = int(input("Digite o número da tarefa que deseja concluir: "))
    conclu_taref = conclu_taref - 1
    if conclu_taref >= 0 and conclu_taref <= len(tarefas):
        removida = tarefas.pop(conclu_taref)
        tarefas_con.append(removida)
    else:
        print("Digite um número válido. ")

while True:

    print("====Lista de Tarefas====\n")
    print("Selecione")

    ad_tarefa = input(" 1 - Adicionar tarefa\n 2 - Listar tarefas\n 3 - Concluir tarefa\n 4 - Remover tarefa\n 0 - Sair\n \n Escolha : ")

    if ad_tarefa == "1":
        adcionar()
    elif ad_tarefa == "2":  
        for tarefa in tarefas:

    elif ad_tarefa == "3":
        concluir()
    elif ad_tarefa == "4":
        remover()
    elif ad_tarefa == "0":
        break    

