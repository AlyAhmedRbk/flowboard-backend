from flask import request, jsonify
from use_cases.auth_usecase import AuthUseCase

def register():
    user = AuthUseCase.register(request.json)
    return jsonify({"id": user.id, "email": user.email})

def login():
    token = AuthUseCase.login(request.json)
    return jsonify({"token": token})