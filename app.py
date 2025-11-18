from flask import Flask, jsonify, request

app = Flask(__name__)

# Store all users here
users = {}

# ---------------------------
# CREATE USER (POST)
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    if "email" not in data or "name" not in data:
        return jsonify({"message": "email and name are required"}), 400

    user_id = len(users) + 1

    users[user_id] = {"email": data["email"],"name": data["name"]}

    return jsonify({"id": user_id,"email": data["email"],"name": data["name"]}), 201


# ---------------------------
# GET ALL USERS (GET)
@app.route('/users', methods=['GET'])
def get_users():
    output = []

    for id, data in users.items():
        output.append({
            "id": id,
            "email": data["email"],
            "name": data["name"]
        })

    return jsonify(output), 200


# ---------------------------
# GET SINGLE USER (GET)
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    return jsonify({"id": user_id,"email": user["email"],"name": user["name"]}), 200


# ---------------------------
# UPDATE USER (PUT)
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    user = users.get(user_id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    if "email" not in data or "name" not in data:
        return jsonify({"message": "email and name are required"}), 400

    users[user_id] = {"email": data["email"],"name": data["name"]}

    return jsonify({"id": user_id,"email": data["email"],"name": data["name"]}), 200


# ---------------------------
# DELETE USER (DELETE)
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"message": "User not found"}), 404

    del users[user_id]

    return jsonify({"message": "User deleted"}), 200


app.run(debug=True)
