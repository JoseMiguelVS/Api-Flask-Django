from flask import jsonify

def ok(data=None, status=200):
    return jsonify({"ok": True, "data": data}), status

def created(data=None):
    return jsonify({"ok": True, "data": data}), 201

def fail(message="Error", status=400):
    return jsonify({"ok": False, "error": message}), status
