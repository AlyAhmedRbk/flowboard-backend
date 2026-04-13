from infrastructure.models import BoardModel
from repositories.board_repository import BoardRepository

class BoardUseCase:
    @staticmethod
    def create(data, user_id):
        board = BoardModel(title=data["title"], owner_id=user_id)
        return BoardRepository.create(board)

    @staticmethod
    def get(user_id):
        return BoardRepository.get_by_user(user_id)