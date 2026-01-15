"""
Sample Data Generator - Creates synthetic financial transactions
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Tuple

class SampleDataGenerator:
    """Generates synthetic transaction data for testing"""
    
    def __init__(self, random_state: int = 42):
        np.random.seed(random_state)
    
    def generate_credit_card_data(self, n_samples: int = 10000,
                                   anomaly_ratio: float = 0.02) -> pd.DataFrame:
        """Generate synthetic credit card transactions"""
        n_anomalies = int(n_samples * anomaly_ratio)
        n_normal = n_samples - n_anomalies
        
        # Normal transactions
        normal_data = {
            'amount': np.random.lognormal(4, 1, n_normal),
            'hour': np.random.choice(range(8, 22), n_normal),
            'day_of_week': np.random.choice(range(7), n_normal),
            'merchant_category': np.random.choice(range(20), n_normal),
            'is_online': np.random.binomial(1, 0.3, n_normal),
            'is_fraud': np.zeros(n_normal)
        }
        
        # Anomalous transactions
        anomaly_data = {
            'amount': np.random.lognormal(7, 1.5, n_anomalies),
            'hour': np.random.choice([0, 1, 2, 3, 4, 23], n_anomalies),
            'day_of_week': np.random.choice(range(7), n_anomalies),
            'merchant_category': np.random.choice(range(20), n_anomalies),
            'is_online': np.random.binomial(1, 0.8, n_anomalies),
            'is_fraud': np.ones(n_anomalies)
        }
        
        df = pd.concat([pd.DataFrame(normal_data), pd.DataFrame(anomaly_data)])
        return df.sample(frac=1).reset_index(drop=True)
    
    def generate_wire_transfer_data(self, n_samples: int = 5000) -> pd.DataFrame:
        """Generate synthetic wire transfer data"""
        # Wire transfer generation logic
        pass
    
    def generate_aml_data(self, n_samples: int = 5000) -> pd.DataFrame:
        """Generate synthetic AML screening data"""
        # AML data generation logic
        pass
