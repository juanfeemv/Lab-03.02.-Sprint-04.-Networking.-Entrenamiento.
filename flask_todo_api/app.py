from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = []
next_id = 1


def _find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks), 200


@app.route("/tasks", methods=["POST"])
def create_task():
    global next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or "title" not in data:
        return jsonify({"error": "El cuerpo debe incluir el campo 'title'."}), 400

    title = data["title"]
    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "El campo 'title' debe ser un string no vacío."}), 400

    task = {
        "id": next_id,
        "title": title.strip(),
        "completed": False,
    }
    next_id += 1
    tasks.append(task)
    return jsonify(task), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id: int):
    task = _find_task(task_id)
    if task is None:
        return jsonify({"error": "Tarea no encontrada."}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Cuerpo JSON inválido."}), 400

    if "title" in data:
        title = data["title"]
        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "El campo 'title' debe ser un string no vacío."}), 400
        task["title"] = title.strip()

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return jsonify({"error": "El campo 'completed' debe ser un booleano."}), 400
        task["completed"] = data["completed"]

    return jsonify(task), 200


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id: int):
    task = _find_task(task_id)
    if task is None:
        return jsonify({"error": "Tarea no encontrada."}), 404

    tasks.remove(task)
    return jsonify({"message": "Tarea eliminada."}), 200


if __name__ == "__main__":
    app.run()
