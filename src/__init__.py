from flask import Flask, session



def create_app(config_name='default'):
    app = Flask(__name__)
    from src.config.config import config
    app.config.from_object(config[config_name])

    from src.controllers.clientes_controller  import cliente_bp
    from src.controllers.home_controller      import home_bp
    from src.controllers.auth_controller      import auth_bp
    app.register_blueprint(cliente_bp,   url_prefix='/clientes')
    app.register_blueprint(home_bp,      url_prefix='/')
    app.register_blueprint(auth_bp,      url_prefix='/auth')

    return app