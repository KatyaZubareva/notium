from flask import Flask

# defining function
def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'xjghvyf628hHHFDxez4z56f2v77GYdFFF5653fskxcm8'

    from .views import views
    from .auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    return app