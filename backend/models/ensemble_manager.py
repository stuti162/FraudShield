"""
Ensemble Manager
Orchestrates multiple anomaly detection models
"""

import numpy as np
from typing import List, Dict, Any
from .isolation_forest import IsolationForestDetector
from .local_outlier_factor import LOFDetector
from .one_class_svm import OneClassSVMDetector
from .autoencoder import AutoEncoderDetector

class EnsembleManager:
    """
    Manages ensemble of anomaly detectors.
    Supports multiple combination strategies.
    """
    
    AVAILABLE_MODELS = {
        'isolation_forest': IsolationForestDetector,
        'lof': LOFDetector,
        'one_class_svm': OneClassSVMDetector,
        'autoencoder': AutoEncoderDetector
    }
    
    COMBINATION_METHODS = ['average', 'max', 'weighted', 'voting']
    
    def __init__(self, models: List[str] = None, 
                 combination_method: str = 'average'):
        self.models = models or ['isolation_forest', 'lof']
        self.combination_method = combination_method
        self.detectors = {}
        self.weights = None
    
    def fit(self, X, y=None):
        """Fit all ensemble models"""
        for model_name in self.models:
            detector_class = self.AVAILABLE_MODELS[model_name]
            detector = detector_class()
            detector.fit(X)
            self.detectors[model_name] = detector
        return self
    
    def predict(self, X) -> np.ndarray:
        """Predict using ensemble"""
        scores = self._get_ensemble_scores(X)
        threshold = np.percentile(scores, 90)
        return (scores > threshold).astype(int)
    
    def _get_ensemble_scores(self, X) -> np.ndarray:
        """Combine scores from all detectors"""
        all_scores = []
        for detector in self.detectors.values():
            all_scores.append(detector.decision_function(X))
        
        if self.combination_method == 'average':
            return np.mean(all_scores, axis=0)
        elif self.combination_method == 'max':
            return np.max(all_scores, axis=0)
        else:
            return np.mean(all_scores, axis=0)
    
    def get_model_scores(self, X) -> Dict[str, np.ndarray]:
        """Get individual model scores"""
        return {name: det.decision_function(X) 
                for name, det in self.detectors.items()}
