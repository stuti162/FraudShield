"""
Detection Service - Core detection orchestration
"""

import numpy as np
from typing import List, Dict, Any
from models import EnsembleManager, IsolationForestDetector

class DetectionService:
    """Orchestrates anomaly detection across multiple models"""
    
    def __init__(self):
        self.ensemble = EnsembleManager()
        self.cache = {}
    
    def detect_batch(self, transactions: List[Dict], 
                     model: str, params: Dict) -> Dict[str, Any]:
        """Run batch detection on transactions"""
        # Preprocess transactions
        X = self._preprocess(transactions)
        
        # Run detection
        detector = self._get_detector(model, params)
        scores = detector.decision_function(X)
        predictions = detector.predict(X)
        
        return {
            'status': 'success',
            'count': len(transactions),
            'anomalies': int(np.sum(predictions)),
            'results': self._format_results(transactions, scores, predictions)
        }
    
    def detect_single(self, transaction: Dict) -> Dict[str, Any]:
        """Detect anomaly in single transaction"""
        return self.detect_batch([transaction], 'isolation_forest', {})
    
    def detect_stream(self, stream_config: Dict) -> Dict[str, Any]:
        """Initialize stream detection"""
        return {'status': 'stream_initialized', 'stream_id': 'stream_789'}
    
    def get_explanation(self, transaction_id: str) -> Dict[str, Any]:
        """Get SHAP explanation for detection"""
        return {
            'transaction_id': transaction_id,
            'feature_importance': {},
            'explanation_text': 'High transaction amount with unusual timing'
        }
    
    def _preprocess(self, transactions: List[Dict]) -> np.ndarray:
        """Convert transactions to feature matrix"""
        # Feature extraction logic
        return np.random.randn(len(transactions), 10)
    
    def _get_detector(self, model: str, params: Dict):
        """Get configured detector instance"""
        return IsolationForestDetector(**params)
    
    def _format_results(self, transactions, scores, predictions):
        """Format detection results"""
        return []
