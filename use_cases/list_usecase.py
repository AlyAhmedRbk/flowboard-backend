from infrastructure.models import ListModel
from repositories.list_repository import ListRepository

class ListUseCase:
    @staticmethod
    def create(data):
        lst = ListModel(
            title=data["title"],
            board_id=data["board_id"],
            order=data.get("order", 0)
        )
        return ListRepository.create(lst)

    @staticmethod
    def get(board_id):
        return ListRepository.get_by_board(board_id)

    @staticmethod
    def reorder(data):
        ListRepository.update_order(data)