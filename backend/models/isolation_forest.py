"""
Isolation Forest Detector - Tree-based anomaly detection
Custom implementation with enhanced explainability
"""

import numpy as np
from sklearn.ensemble import IsolationForest as SKIsolationForest
from .base_detector import BaseDetector

class IsolationForestDetector(BaseDetector):
    """
    Isolation Forest for anomaly detection.
    Isolates anomalies by randomly selecting features and split values.
    """
    
    def __init__(self, n_estimators=100, max_samples='auto', 
                 contamination=0.1, random_state=42):
        super().__init__(contamination)
        self.n_estimators = n_estimators
        self.max_samples = max_samples
        self.random_state = random_state
        self.model = SKIsolationForest(
            n_estimators=n_estimators,
            max_samples=max_samples,
            contamination=contamination,
            random_state=random_state
        )
    
    def fit(self, X, y=None):
        """Fit the Isolation Forest model"""
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        self.decision_scores_ = -self.model.decision_function(X_scaled)
        self._set_threshold(self.decision_scores_)
        self._fitted = True
        return self
    
    def decision_function(self, X):
        """Compute anomaly scores"""
        X_scaled = self.scaler.transform(X)
        return -self.model.decision_function(X_scaled)
    
    def get_feature_importance(self):
        """Extract feature importance from trees"""
        # Implementation for feature importance extraction
        pass
