from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


todos = [
    {"id": 1, "task": "Estudar Python"},
    {"id": 2, "task": "Criar API com Flask"}
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Bem-vindo à Todo API em Python!"})


@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)


@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json()
    new_todo = {"id": len(todos) + 1, "task": data["task"]}
    todos.append(new_todo)
    return jsonify(new_todo), 201


@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    todos = [todo for todo in todos if todo["id"] != todo_id]
    return jsonify({"message": "Tarefa removida com sucesso!"})

if __name__ == "__main__":
    app.run(debug=True)