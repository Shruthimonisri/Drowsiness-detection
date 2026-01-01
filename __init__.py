from flask import Flask
from .routes import main
import os

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your_secret_key'
    app.config['DATABASE'] = os.path.join(app.root_path, 'drowsiness.db')

    from . import db
    db.init_app(app)

    app.register_blueprint(main)

    return app