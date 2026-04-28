tarefas =  []

def cadastrar_tarefa(descricao, data, status):
    tarefa = {
        "descrição": descricao,
        "data": data,
        "status": status
    }

    tarefas.append(tarefa)

def listar_tarefas():
    return tarefas
    

