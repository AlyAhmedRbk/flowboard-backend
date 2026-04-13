from flask import request, jsonify
from flask_jwt_extended import get_jwt_identity
from use_cases.board_usecase import BoardUseCase

def create_board():
    user_id = get_jwt_identity()
    board = BoardUseCase.create(request.json, user_id)
    return jsonify({"id": board.id, "title": board.title})

def get_boards():
    user_id = get_jwt_identity()
    boards = BoardUseCase.get(user_id)

    return jsonify([{"id": b.id, "title": b.title} for b in boards])