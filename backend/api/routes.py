"""
API Routes - Main API blueprint for FraudShield
"""

from flask import Blueprint
from .detection_api import detection_bp
from .model_api import model_bp
from .analytics_api import analytics_bp

api_blueprint = Blueprint('api', __name__)

# Register sub-blueprints
api_blueprint.register_blueprint(detection_bp, url_prefix='/detect')
api_blueprint.register_blueprint(model_bp, url_prefix='/models')
api_blueprint.register_blueprint(analytics_bp, url_prefix='/analytics')

@api_blueprint.route('/docs')
def api_docs():
    """API documentation endpoint"""
    return {
        'title': 'FraudShield API',
        'version': '1.0.0',
        'endpoints': {
            'detection': '/api/v1/detect',
            'models': '/api/v1/models',
            'analytics': '/api/v1/analytics'
        }
    }
