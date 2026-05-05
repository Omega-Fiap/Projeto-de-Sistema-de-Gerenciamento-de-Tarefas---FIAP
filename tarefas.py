tarefas =  []

def cadastrar_tarefa(descricao, data, status):
    tarefa = {
        "descrição": descricao,
        "data": data,
        "status": status
    }

    tarefas.append(tarefa)
     
    with open("tarefas.txt", "w") as arquivo:
        for t in tarefas:
            arquivo.write(f"{t}\n")

def listar_tarefas():
    return tarefas
    

