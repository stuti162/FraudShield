"""
Validators - Input validation utilities
"""

from typing import Dict, List, Any, Optional
from pydantic import BaseModel, validator
import numpy as np

class TransactionSchema(BaseModel):
    """Schema for transaction data validation"""
    transaction_id: str
    amount: float
    timestamp: Optional[str]
    account_id: Optional[str]
    merchant_id: Optional[str]
    category: Optional[str]
    
    @validator('amount')
    def amount_must_be_positive(cls, v):
        if v < 0:
            raise ValueError('Amount must be non-negative')
        return v

class DetectionRequestSchema(BaseModel):
    """Schema for detection API requests"""
    transactions: List[Dict[str, Any]]
    model: str = 'isolation_forest'
    params: Dict[str, Any] = {}
    
    @validator('model')
    def model_must_be_valid(cls, v):
        valid_models = ['isolation_forest', 'lof', 'one_class_svm', 
                       'autoencoder', 'vae', 'deep_svdd', 'ensemble']
        if v not in valid_models:
            raise ValueError(f'Model must be one of {valid_models}')
        return v

def validate_array_input(X: np.ndarray) -> bool:
    """Validate numpy array input"""
    if not isinstance(X, np.ndarray):
        return False
    if X.ndim != 2:
        return False
    if np.isnan(X).any():
        return False
    return True

def validate_contamination(contamination: float) -> bool:
    """Validate contamination parameter"""
    return 0 < contamination < 0.5
