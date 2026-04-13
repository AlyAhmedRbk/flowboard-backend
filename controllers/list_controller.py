from flask import request, jsonify
from use_cases.list_usecase import ListUseCase

def create_list():
    lst = ListUseCase.create(request.json)
    return jsonify({"id": lst.id, "title": lst.title})

def get_lists(board_id):
    lists = ListUseCase.get(board_id)
    return jsonify([{"id": l.id, "title": l.title, "order": l.order} for l in lists])

def reorder_lists():
    ListUseCase.reorder(request.json)
    return jsonify({"message": "updated"})