from flask import Flask
from controlador_juego import init_routes
from models import db
from api.routes import api_bp

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:2004@localhost/juegos'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ✅ inicializa la conexión con la app
db.init_app(app)

app.register_blueprint(api_bp)


init_routes(app)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(port=8000, debug=True)
