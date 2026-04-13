from flask import jsonify

def handle_exception(e):
    print("ERROR:", str(e))  # log to console

    return jsonify({
        "error": str(e),
        "status": "failed"
    }), 400