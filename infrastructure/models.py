from infrastructure.db import db

task_users = db.Table(
    "task_users",
    db.Column("task_id", db.Integer, db.ForeignKey("tasks.id")),
    db.Column("user_id", db.Integer, db.ForeignKey("users.id"))
)

class UserModel(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(255))


class BoardModel(db.Model):
    __tablename__ = "boards"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    lists = db.relationship("ListModel", cascade="all, delete")


class ListModel(db.Model):
    __tablename__ = "lists"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    order = db.Column(db.Integer)

    board_id = db.Column(db.Integer, db.ForeignKey("boards.id"))

    tasks = db.relationship("TaskModel", cascade="all, delete")


class TaskModel(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    description = db.Column(db.Text)
    due_date = db.Column(db.DateTime)
    order = db.Column(db.Integer)

    list_id = db.Column(db.Integer, db.ForeignKey("lists.id"))

    assigned_users = db.relationship("UserModel", secondary=task_users)