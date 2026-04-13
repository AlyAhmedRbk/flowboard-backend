from infrastructure.models import ListModel
from infrastructure.db import db

class ListRepository:
    @staticmethod
    def create(lst):
        db.session.add(lst)
        db.session.commit()
        return lst

    @staticmethod
    def get_by_board(board_id):
        return ListModel.query.filter_by(board_id=board_id).order_by(ListModel.order).all()

    @staticmethod
    def update_order(lists_data):
        for item in lists_data:
            lst = ListModel.query.get(item["id"])
            lst.order = item["order"]
        db.session.commit()