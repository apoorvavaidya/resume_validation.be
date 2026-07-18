from flask import Flask
from flask_cors import CORS
from config import Config
from routers.api_routes import api

def create_app():
    app=Flask(__name__)
    app.config.from_object(Config)
    CORS(app, origins=["http://localhost:3000"])

    app.register_blueprint(api)

    @app.route("/health")
    def health():
        return {"status":"ok"}

    return app

if __name__=="__main__":
    app=create_app()
    app.run(debug=True, port=5000)        