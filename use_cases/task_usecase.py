from infrastructure.models import TaskModel, UserModel
from repositories.task_repository import TaskRepository

class TaskUseCase:
    @staticmethod
    def create(data):
        users = UserModel.query.filter(UserModel.id.in_(data.get("assigned_users", []))).all()

        task = TaskModel(
            title=data["title"],
            description=data.get("description"),
            due_date=data.get("due_date"),
            list_id=data["list_id"],
            order=data.get("order", 0),
            assigned_users=users
        )

        return TaskRepository.create(task)

    @staticmethod
    def get(list_id):
        return TaskRepository.get_by_list(list_id)

    @staticmethod
    def move(data):
        TaskRepository.update_positions(data)