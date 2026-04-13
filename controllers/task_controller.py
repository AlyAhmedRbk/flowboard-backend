from flask import request, jsonify
from use_cases.task_usecase import TaskUseCase

def create_task():
    task = TaskUseCase.create(request.json)
    return jsonify({"id": task.id, "title": task.title})

def get_tasks(list_id):
    tasks = TaskUseCase.get(list_id)

    return jsonify([
        {
            "id": t.id,
            "title": t.title,
            "order": t.order,
            "list_id": t.list_id
        } for t in tasks
    ])

def move_tasks():
    TaskUseCase.move(request.json)
    return jsonify({"message": "updated"})