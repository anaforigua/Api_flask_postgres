from flask import Flask
from flask_cors import CORS
from flasgger import Swagger
from routes.user_routes import user_routes

app = Flask(__name__)

CORS(app)

# Swagger
Swagger(app)

app.register_blueprint(
    user_routes,
    url_prefix="/api/users"
)

@app.route("/")
def home():
    return {
        "message": "API funcionando correctamente"
    }

if __name__ == "__main__":
    app.run(debug=True)