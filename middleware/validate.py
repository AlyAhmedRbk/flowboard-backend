from flask import request, jsonify
from functools import wraps

def validate(schema):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            try:
                data = schema(**request.json)
                return fn(data.dict(), *args, **kwargs)
            except Exception as e:
                return jsonify({"error": str(e)}), 400

        return wrapper
    return decorator