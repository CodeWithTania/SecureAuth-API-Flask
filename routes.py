from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from services import register_user, authenticate_user, update_password, check_user_exists

def initialize_routes(app):

    # 1. SIGNUP
    @app.route('/api/signup', methods=['POST'])
    def signup():
        if register_user(request.json):
            return jsonify({"message": "Account created!"}), 201
        else:
            return jsonify({"error": "Email already exists"}), 400

    # 2. LOGIN
    @app.route('/api/login', methods=['POST'])
    def login():
        token = authenticate_user(request.json)
        if token:
            return jsonify({"access_token": token}), 200
        else:
            return jsonify({"error": "Invalid email or password"}), 401

    # 3. FORGET PASSWORD
    @app.route('/api/forget', methods=['POST'])
    def forget():
        email = request.json.get('email')
        if check_user_exists(email):
            return jsonify({"message": " OTP sent to email"}), 200
        else:
            return jsonify({"error": "User not found"}), 404

    # 4. CHANGE PASSWORD
    @app.route('/api/change-password', methods=['POST'])
    @jwt_required()
    def change_password():
        user_id = get_jwt_identity()
        new_pw = request.json.get('new_password')
        
        if update_password(user_id, new_pw):
            return jsonify({"message": "Password updated!"}), 200
        else:
            return jsonify({"error": "User not found"}), 404