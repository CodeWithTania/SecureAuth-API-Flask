from flask import Flask
from models import db, bcrypt
from routes import initialize_routes
from flask_jwt_extended import JWTManager

app = Flask(__name__)

# Configurations
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['JWT_SECRET_KEY'] = 'my_precious_secret' 

# Initialize
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

# Register Routes
initialize_routes(app)

# Create Database
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)