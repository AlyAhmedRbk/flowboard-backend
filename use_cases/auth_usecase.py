import bcrypt
from flask_jwt_extended import create_access_token
from infrastructure.models import UserModel
from repositories.user_repository import UserRepository

class AuthUseCase:
    @staticmethod
    def register(data):
        hashed = bcrypt.hashpw(data["password"].encode(), bcrypt.gensalt()).decode()

        user = UserModel(
            name=data["name"],
            email=data["email"],
            password=hashed
        )

        return UserRepository.create(user)

    @staticmethod
    def login(data):
        user = UserRepository.get_by_email(data["email"])

        if not user:
            raise Exception("User not found")

        if not bcrypt.checkpw(data["password"].encode(), user.password.encode()):
            raise Exception("Invalid password")

        token = create_access_token(identity=user.id)
        return token