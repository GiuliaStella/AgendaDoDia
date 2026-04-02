from flask import Flask, render_template, request, redirect
import json  # para salvar tarefas em arquivo
import os    # para verificar se o arquivo existe
from datetime import datetime  # pegar data e hora atual

app = Flask(__name__)

# nome do arquivo onde as tarefas serão salvas
FILE = "tasks.json"


#  Carrega tarefas do arquivo 
def load_tasks():
    if os.path.exists(FILE):  # verifica se o arquivo já existe
        with open(FILE, "r") as f:
            return json.load(f)  # lê o JSON e transforma em lista Python
    return []  # se não existir, retorna lista vazia



def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)  # salva 


# carrega as tarefas ao iniciar o app
tasks = load_tasks()


#  home
@app.route("/", methods=["GET", "POST"])
def index():
    global tasks

    #  adicionar tarefa
    if request.method == "POST":
        task_text = request.form.get("task")  # pega o texto do input

        if task_text:
            # adiciona nova tarefa 
            tasks.append({
                "text": task_text,
                "done": False,  # começa como não concluída
                "date": datetime.now().strftime("%d/%m %H:%M")  # data atual
            })

            save_tasks(tasks)  # salva no arquivo

        return redirect("/")  # recarrega a página

    
    filter_type = request.args.get("filter", "all")

    
    if filter_type == "done":
        filtered = [t for t in tasks if t["done"]]
    elif filter_type == "todo":
        filtered = [t for t in tasks if not t["done"]]
    else:
        filtered = tasks

    # envia tarefas para o HTML
    return render_template("index.html", tasks=filtered, current_filter=filter_type)


#  Marca como concluída ou não
@app.route("/toggle/<int:task_id>")
def toggle(task_id):
    global tasks

    if 0 <= task_id < len(tasks): 
        tasks[task_id]["done"] = not tasks[task_id]["done"]
        save_tasks(tasks)

    return redirect("/")


#  Deletar tarefa
@app.route("/delete/<int:task_id>")
def delete(task_id):
    global tasks

    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)  # remove da lista
        save_tasks(tasks)

    return redirect("/")


#  Inicia o servidor
if __name__ == "__main__":
    app.run(debug=True) 