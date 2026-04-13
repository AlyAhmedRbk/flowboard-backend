from main import create_app
from infrastructure.db import db
from infrastructure.models import UserModel, BoardModel
import bcrypt

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    password = bcrypt.hashpw("123456".encode(), bcrypt.gensalt()).decode()

    user = UserModel(name="Ali", email="ali@test.com", password=password)
    db.session.add(user)
    db.session.commit()

    board = BoardModel(title="Demo Board", owner_id=user.id)
    db.session.add(board)
    db.session.commit()

    print("Seeded")