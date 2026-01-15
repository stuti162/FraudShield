"""
Unit tests for Isolation Forest detector
"""

import pytest
import numpy as np
from backend.models.isolation_forest import IsolationForestDetector

class TestIsolationForestDetector:
    
    @pytest.fixture
    def detector(self):
        return IsolationForestDetector(n_estimators=50, contamination=0.1)
    
    @pytest.fixture
    def sample_data(self):
        np.random.seed(42)
        normal = np.random.randn(100, 5)
        anomalies = np.random.randn(10, 5) + 5
        return np.vstack([normal, anomalies])
    
    def test_fit(self, detector, sample_data):
        detector.fit(sample_data)
        assert detector._fitted == True
        assert detector.threshold_ is not None
    
    def test_predict(self, detector, sample_data):
        detector.fit(sample_data)
        predictions = detector.predict(sample_data)
        assert len(predictions) == len(sample_data)
        assert set(predictions).issubset({0, 1})
    
    def test_decision_function(self, detector, sample_data):
        detector.fit(sample_data)
        scores = detector.decision_function(sample_data)
        assert len(scores) == len(sample_data)
        assert all(isinstance(s, (int, float)) for s in scores)
    
    def test_contamination_parameter(self, sample_data):
        detector = IsolationForestDetector(contamination=0.2)
        detector.fit(sample_data)
        predictions = detector.predict(sample_data)
        anomaly_rate = np.mean(predictions)
        assert 0.1 < anomaly_rate < 0.3
