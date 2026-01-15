"""
Base Detector - Abstract base class for all anomaly detectors
Implements PyOD-compatible interface for FraudShield
"""

from abc import ABC, abstractmethod
import numpy as np
from sklearn.preprocessing import StandardScaler

class BaseDetector(ABC):
    """
    Abstract base class for anomaly detection models.
    All custom detectors must inherit from this class.
    """
    
    def __init__(self, contamination=0.1):
        self.contamination = contamination
        self.scaler = StandardScaler()
        self.threshold_ = None
        self.decision_scores_ = None
        self._fitted = False
    
    @abstractmethod
    def fit(self, X, y=None):
        """Fit the detector on training data"""
        pass
    
    @abstractmethod
    def decision_function(self, X):
        """Compute anomaly scores for samples"""
        pass
    
    def predict(self, X):
        """Predict anomaly labels (0: normal, 1: anomaly)"""
        scores = self.decision_function(X)
        return (scores > self.threshold_).astype(int)
    
    def fit_predict(self, X, y=None):
        """Fit and predict in one step"""
        self.fit(X, y)
        return self.predict(X)
    
    def _set_threshold(self, scores):
        """Set threshold based on contamination rate"""
        self.threshold_ = np.percentile(scores, 100 * (1 - self.contamination))
