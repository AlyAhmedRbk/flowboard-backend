from infrastructure.models import BoardModel
from infrastructure.db import db

class BoardRepository:
    @staticmethod
    def create(board):
        db.session.add(board)
        db.session.commit()
        return board

    @staticmethod
    def get_by_user(user_id):
        return BoardModel.query.filter_by(owner_id=user_id).all()

    @staticmethod
    def delete(board_id):
        board = BoardModel.query.get(board_id)
        db.session.delete(board)
        db.session.commit()