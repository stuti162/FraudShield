"""
Unit tests for AutoEncoder detector
"""

import pytest
import numpy as np
from backend.models.autoencoder import AutoEncoderDetector

class TestAutoEncoderDetector:
    
    @pytest.fixture
    def detector(self):
        return AutoEncoderDetector(
            hidden_neurons=[32, 16, 16, 32],
            epochs=5,
            batch_size=32
        )
    
    @pytest.fixture
    def sample_data(self):
        np.random.seed(42)
        return np.random.randn(200, 10)
    
    def test_model_build(self, detector, sample_data):
        detector.fit(sample_data)
        assert detector.model is not None
        assert detector._fitted == True
    
    def test_reconstruction_error(self, detector, sample_data):
        detector.fit(sample_data)
        scores = detector.decision_function(sample_data)
        assert len(scores) == len(sample_data)
        assert all(s >= 0 for s in scores)
    
    def test_anomaly_detection(self, detector):
        np.random.seed(42)
        normal = np.random.randn(100, 10)
        detector.fit(normal)
        
        anomaly = np.random.randn(1, 10) + 10
        normal_score = detector.decision_function(normal[:1])
        anomaly_score = detector.decision_function(anomaly)
        
        assert anomaly_score[0] > normal_score[0]
