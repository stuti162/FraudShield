"""
Metrics - Evaluation metrics for anomaly detection
"""

import numpy as np
from sklearn.metrics import (
    precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score,
    confusion_matrix
)
from typing import Dict, Any

class MetricsCalculator:
    """Calculates evaluation metrics for anomaly detection"""
    
    def __init__(self):
        self.metrics_history = []
    
    def calculate_all(self, y_true: np.ndarray, y_pred: np.ndarray,
                      y_scores: np.ndarray = None) -> Dict[str, float]:
        """Calculate all evaluation metrics"""
        metrics = {
            'precision': precision_score(y_true, y_pred, zero_division=0),
            'recall': recall_score(y_true, y_pred, zero_division=0),
            'f1_score': f1_score(y_true, y_pred, zero_division=0)
        }
        
        if y_scores is not None:
            try:
                metrics['auc_roc'] = roc_auc_score(y_true, y_scores)
                metrics['auc_pr'] = average_precision_score(y_true, y_scores)
            except:
                pass
        
        # Confusion matrix
        cm = confusion_matrix(y_true, y_pred)
        if cm.shape == (2, 2):
            metrics['true_negatives'] = int(cm[0, 0])
            metrics['false_positives'] = int(cm[0, 1])
            metrics['false_negatives'] = int(cm[1, 0])
            metrics['true_positives'] = int(cm[1, 1])
        
        self.metrics_history.append(metrics)
        return metrics
    
    def calculate_threshold_metrics(self, y_true: np.ndarray,
                                   y_scores: np.ndarray,
                                   thresholds: list) -> Dict[str, list]:
        """Calculate metrics at different thresholds"""
        results = {'thresholds': thresholds, 'precision': [], 'recall': [], 'f1': []}
        
        for threshold in thresholds:
            y_pred = (y_scores >= threshold).astype(int)
            results['precision'].append(precision_score(y_true, y_pred, zero_division=0))
            results['recall'].append(recall_score(y_true, y_pred, zero_division=0))
            results['f1'].append(f1_score(y_true, y_pred, zero_division=0))
        
        return results
