from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

load_dotenv()

def create_app():
    app = Flask(__name__)
    
    CORS(app, origins=["http://localhost:5173"])
    
    from app.routes.analyze import analyze_bp
    app.register_blueprint(analyze_bp, url_prefix='/api')
    
    @app.get('/health')
    def health():
        return {'status': 'ok'}
    
    return app