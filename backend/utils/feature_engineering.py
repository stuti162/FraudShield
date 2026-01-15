"""
Feature Engineering - Domain-specific feature creation
"""

import pandas as pd
import numpy as np
from typing import List

class FeatureEngineer:
    """Creates features for financial fraud detection"""
    
    def __init__(self):
        self.feature_names = []
    
    def create_transaction_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create transaction-based features"""
        df = df.copy()
        
        # Amount-based features
        df['amount_log'] = np.log1p(df.get('amount', 0))
        df['amount_zscore'] = (df['amount'] - df['amount'].mean()) / df['amount'].std()
        
        # Time-based features
        if 'timestamp' in df.columns:
            df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
            df['day_of_week'] = pd.to_datetime(df['timestamp']).dt.dayofweek
            df['is_weekend'] = df['day_of_week'].isin([5, 6]).astype(int)
            df['is_night'] = df['hour'].isin(range(22, 24)).astype(int) | \
                            df['hour'].isin(range(0, 6)).astype(int)
        
        return df
    
    def create_aggregation_features(self, df: pd.DataFrame, 
                                   group_col: str) -> pd.DataFrame:
        """Create aggregation features by entity"""
        df = df.copy()
        
        if group_col in df.columns:
            agg = df.groupby(group_col)['amount'].agg(['mean', 'std', 'count'])
            agg.columns = [f'{group_col}_amount_{c}' for c in agg.columns]
            df = df.merge(agg, left_on=group_col, right_index=True, how='left')
        
        return df
    
    def create_velocity_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create velocity/frequency features"""
        # Velocity feature creation
        return df
    
    def get_feature_names(self) -> List[str]:
        """Get list of created feature names"""
        return self.feature_names
