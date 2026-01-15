"""
Explainability Service - SHAP-based model explanations
"""

import numpy as np
import shap
from typing import Dict, Any

class ExplainabilityService:
    """Provides SHAP-based explanations for anomaly detections"""
    
    def __init__(self):
        self.explainer = None
        self.feature_names = []
    
    def initialize_explainer(self, model, X_background, feature_names):
        """Initialize SHAP explainer with background data"""
        self.feature_names = feature_names
        self.explainer = shap.KernelExplainer(model.decision_function, X_background)
    
    def explain_prediction(self, X, transaction_id: str) -> Dict[str, Any]:
        """Generate explanation for single prediction"""
        shap_values = self.explainer.shap_values(X)
        
        feature_importance = dict(zip(
            self.feature_names,
            shap_values[0].tolist()
        ))
        
        top_features = sorted(
            feature_importance.items(),
            key=lambda x: abs(x[1]),
            reverse=True
        )[:5]
        
        return {
            'transaction_id': transaction_id,
            'feature_importance': feature_importance,
            'top_contributing_features': top_features,
            'explanation_text': self._generate_text_explanation(top_features)
        }
    
    def _generate_text_explanation(self, top_features) -> str:
        """Generate human-readable explanation"""
        explanations = []
        for feature, importance in top_features:
            direction = "increased" if importance > 0 else "decreased"
            explanations.append(f"{feature} {direction} anomaly score")
        return "; ".join(explanations)
    
    def get_global_importance(self, X) -> Dict[str, float]:
        """Get global feature importance across dataset"""
        shap_values = self.explainer.shap_values(X)
        mean_abs_shap = np.mean(np.abs(shap_values), axis=0)
        return dict(zip(self.feature_names, mean_abs_shap.tolist()))
