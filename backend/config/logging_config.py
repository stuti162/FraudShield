"""
Logging configuration for FraudShield
"""

import logging
import sys
from logging.handlers import RotatingFileHandler

def setup_logging(app):
    """Configure application logging"""
    
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    
    # File handler
    file_handler = RotatingFileHandler(
        'logs/fraudshield.log',
        maxBytes=10485760,
        backupCount=10
    )
    file_handler.setFormatter(formatter)
    
    app.logger.addHandler(console_handler)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
