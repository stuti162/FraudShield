"""
FraudShield Detection Models
Custom implementations of PyOD-compatible anomaly detectors
"""

from .base_detector import BaseDetector
from .isolation_forest import IsolationForestDetector
from .local_outlier_factor import LOFDetector
from .one_class_svm import OneClassSVMDetector
from .autoencoder import AutoEncoderDetector
from .vae_detector import VAEDetector
from .deep_svdd import DeepSVDDDetector
from .lscp_ensemble import LSCPEnsemble
from .xgbod_detector import XGBODDetector
from .ensemble_manager import EnsembleManager

__all__ = [
    'BaseDetector',
    'IsolationForestDetector',
    'LOFDetector',
    'OneClassSVMDetector',
    'AutoEncoderDetector',
    'VAEDetector',
    'DeepSVDDDetector',
    'LSCPEnsemble',
    'XGBODDetector',
    'EnsembleManager'
]
