from datetime import datetime
from flask import request

def log_request():
    print(f"[{datetime.now()}] {request.method} {request.path}")