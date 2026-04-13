from flask import Blueprint
from flask_jwt_extended import jwt_required

from controllers.auth_controller import register, login
from controllers.board_controller import create_board, get_boards
from controllers.list_controller import create_list, get_lists, reorder_lists
from controllers.task_controller import create_task, get_tasks, move_tasks

api = Blueprint("api", __name__)

# AUTH
api.route("/auth/register", methods=["POST"])(register)
api.route("/auth/login", methods=["POST"])(login)

# BOARDS
api.route("/boards", methods=["GET"])(jwt_required()(get_boards))
api.route("/boards", methods=["POST"])(jwt_required()(create_board))

# LISTS
api.route("/lists/<int:board_id>", methods=["GET"])(get_lists)
api.route("/lists", methods=["POST"])(create_list)
api.route("/lists/reorder", methods=["PUT"])(reorder_lists)

# TASKS
api.route("/tasks/<int:list_id>", methods=["GET"])(get_tasks)
api.route("/tasks", methods=["POST"])(create_task)
api.route("/tasks/move", methods=["PUT"])(move_tasks)