from infrastructure.models import TaskModel
from infrastructure.db import db

class TaskRepository:
    @staticmethod
    def create(task):
        db.session.add(task)
        db.session.commit()
        return task

    @staticmethod
    def get_by_list(list_id):
        return TaskModel.query.filter_by(list_id=list_id).order_by(TaskModel.order).all()

    @staticmethod
    def update_positions(tasks):
        for t in tasks:
            task = TaskModel.query.get(t["id"])
            task.order = t["order"]
            task.list_id = t["list_id"]
        db.session.commit()