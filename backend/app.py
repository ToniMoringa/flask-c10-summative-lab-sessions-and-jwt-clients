from flask import Flask
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
from models import db, bcrypt
from auth_routes import auth_bp

def create_app():
    app = Flask(__name__)
    
    # Config
    app.config['SECRET_KEY'] = 'your_super_secret_flask_key_here'
    app.config['JWT_SECRET_KEY'] = 'your_jwt_secret_key_here_must_be_different'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workouts.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt = JWTManager(app)
    migrate = Migrate(app, db)
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)