from flask import Flask, request, jsonify

app = Flask(__name__)
notes = []

@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes), 200

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()
    if not data or "note" not in data:
        return jsonify({"error": "Missing note"}), 400
    notes.append(data["note"])
    return jsonify({"message": "Note added"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
