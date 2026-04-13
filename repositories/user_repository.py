from infrastructure.models import UserModel
from infrastructure.db import db

class UserRepository:
    @staticmethod
    def create(user):
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def get_by_email(email):
        return UserModel.query.filter_by(email=email).first()

    @staticmethod
    def get_all():
        return UserModel.query.all()