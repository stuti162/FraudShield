"""
Local Outlier Factor (LOF) Detector
Density-based anomaly detection for financial transactions
"""

import numpy as np
from sklearn.neighbors import LocalOutlierFactor
from .base_detector import BaseDetector

class LOFDetector(BaseDetector):
    """
    Local Outlier Factor detector.
    Detects anomalies based on local density deviation.
    """
    
    def __init__(self, n_neighbors=20, contamination=0.1, 
                 metric='minkowski', novelty=True):
        super().__init__(contamination)
        self.n_neighbors = n_neighbors
        self.metric = metric
        self.model = LocalOutlierFactor(
            n_neighbors=n_neighbors,
            contamination=contamination,
            metric=metric,
            novelty=novelty
        )
    
    def fit(self, X, y=None):
        """Fit the LOF model"""
        X_scaled = self.scaler.fit_transform(X)
        self.model.fit(X_scaled)
        self.decision_scores_ = -self.model.negative_outlier_factor_
        self._set_threshold(self.decision_scores_)
        self._fitted = True
        return self
    
    def decision_function(self, X):
        """Compute LOF scores for new samples"""
        X_scaled = self.scaler.transform(X)
        return -self.model.decision_function(X_scaled)
    
    def get_neighbor_distances(self, X):
        """Get distances to k-nearest neighbors"""
        # Returns neighbor distance information for visualization
        pass
