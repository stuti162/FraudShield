"""
Preprocessing Service - Data preprocessing pipeline
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder

class PreprocessingService:
    """Handles data preprocessing for anomaly detection"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.encoders = {}
        self.feature_columns = []
    
    def fit_transform(self, df: pd.DataFrame) -> np.ndarray:
        """Fit preprocessors and transform data"""
        df_processed = self._handle_missing(df)
        df_processed = self._encode_categoricals(df_processed)
        df_processed = self._engineer_features(df_processed)
        
        X = df_processed[self.feature_columns].values
        return self.scaler.fit_transform(X)
    
    def transform(self, df: pd.DataFrame) -> np.ndarray:
        """Transform new data using fitted preprocessors"""
        df_processed = self._handle_missing(df)
        df_processed = self._encode_categoricals(df_processed)
        df_processed = self._engineer_features(df_processed)
        
        X = df_processed[self.feature_columns].values
        return self.scaler.transform(X)
    
    def _handle_missing(self, df: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values"""
        return df.fillna(df.median(numeric_only=True))
    
    def _encode_categoricals(self, df: pd.DataFrame) -> pd.DataFrame:
        """Encode categorical variables"""
        for col in df.select_dtypes(include=['object']).columns:
            if col not in self.encoders:
                self.encoders[col] = LabelEncoder()
                df[col] = self.encoders[col].fit_transform(df[col].astype(str))
            else:
                df[col] = self.encoders[col].transform(df[col].astype(str))
        return df
    
    def _engineer_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create derived features"""
        # Feature engineering logic
        return df
