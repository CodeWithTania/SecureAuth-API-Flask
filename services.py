from models import db, bcrypt, User
from flask_jwt_extended import create_access_token

def register_user(data):
    user_check = User.query.filter_by(email=data.get('email')).first()
    if user_check:
        return False
    
    hashed_pw = bcrypt.generate_password_hash(data.get('password')).decode('utf-8')
    new_user = User(email=data.get('email'), password=hashed_pw)
    db.session.add(new_user)
    db.session.commit()
    return True

def authenticate_user(data):
    user = User.query.filter_by(email=data.get('email')).first()
    if user and bcrypt.check_password_hash(user.password, data.get('password')):
        return create_access_token(identity=str(user.id))
    return None

def check_user_exists(email):
    # Forget password ke liye check
    user = User.query.filter_by(email=email).first()
    if user:
        return True
    return False

def update_password(user_id, new_pw):
    user = User.query.get(user_id)
    if user:
        user.password = bcrypt.generate_password_hash(new_pw).decode('utf-8')
        db.session.commit()
        return True
    return False