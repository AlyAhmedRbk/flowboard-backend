from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from functools import wraps
from flask import jsonify

def auth_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            verify_jwt_in_request()
            user_id = get_jwt_identity()

            # attach user to request context
            return fn(user_id, *args, **kwargs)

        except Exception as e:
            return jsonify({"error": "Unauthorized"}), 401

    return wrapper