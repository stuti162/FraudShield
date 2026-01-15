"""
FraudShield API Module
"""

from .routes import api_blueprint
from .detection_api import detection_bp
from .model_api import model_bp
from .analytics_api import analytics_bp

__all__ = ['api_blueprint', 'detection_bp', 'model_bp', 'analytics_bp']
