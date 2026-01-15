"""
FraudShield Backend - Main Application Entry Point
Enterprise-grade anomaly detection API for financial security
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from api.routes import api_blueprint
from config.settings import Config
from config.logging_config import setup_logging

app = Flask(__name__)
CORS(app)
app.config.from_object(Config)

# Initialize logging
setup_logging(app)

# Register API blueprints
app.register_blueprint(api_blueprint, url_prefix='/api/v1')

@app.route('/health')
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({
        'status': 'healthy',
        'service': 'FraudShield API',
        'version': '1.0.0'
    })

@app.route('/')
def index():
    """API documentation redirect"""
    return jsonify({
        'message': 'Welcome to FraudShield API',
        'docs': '/api/v1/docs',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=Config.DEBUG)
