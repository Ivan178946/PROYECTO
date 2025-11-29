from flask import Flask, render_template
from config import DevConfig
from models import db
from flask_login import LoginManager
from models.entities import User

# Blueprints
from routes.auth import auth_bp
from routes.labs import labs_bp
from routes.equipos import equipos_bp
from routes.reservas import reservas_bp
from routes.soporte import soporte_bp
from routes.admin import admin_bp

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(DevConfig)

    # Ensure instance folder exists
    import os
    os.makedirs(app.instance_path, exist_ok=True)

    # DB
    db.init_app(app)
    with app.app_context():
        db.create_all()

    # Login
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(labs_bp, url_prefix="/labs")
    app.register_blueprint(equipos_bp, url_prefix="/equipos")
    app.register_blueprint(reservas_bp, url_prefix="/reservas")
    app.register_blueprint(soporte_bp, url_prefix="/soporte")
    app.register_blueprint(admin_bp, url_prefix="/admin")

    @app.route("/")
    def index():
        return render_template("inicio.html")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run()