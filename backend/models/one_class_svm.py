"""
One-Class SVM Detector
Kernel-based boundary learning for anomaly detection
"""

import numpy as np
from sklearn.svm import OneClassSVM
from .base_detector import BaseDetector

class OneClassSVMDetector(BaseDetector):
    """
    One-Class SVM for anomaly detection.
    Learns a decision boundary around normal data.
    """
    
    def __init__(self, kernel='rbf', nu=0.1, gamma='scale'):
        super().__init__(contamination=nu)
        self.kernel = kernel
        self.nu = nu
        self.gamma = gamma
        self.model = OneClassSVM(
            kernel=kernel,
            nu=nu,
            gamma=gamma
        )
    
    def fit(self, X, y=None):
        """Fit the One-Class SVM model"""
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        self.decision_scores_ = -self.model.decision_function(X_scaled)
        self._set_threshold(self.decision_scores_)
        self._fitted = True
        return self
    
    def decision_function(self, X):
        """Compute decision function values"""
        X_scaled = self.scaler.transform(X)
        return -self.model.decision_function(X_scaled)
    
    def get_support_vectors(self):
        """Return support vectors for visualization"""
        return self.model.support_vectors_
