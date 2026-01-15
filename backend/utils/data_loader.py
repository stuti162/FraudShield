"""
Data Loader - Utilities for loading datasets
"""

import pandas as pd
import numpy as np
from typing import Tuple, Optional

class DataLoader:
    """Handles loading and validation of datasets"""
    
    SUPPORTED_FORMATS = ['csv', 'json', 'parquet', 'xlsx']
    
    def __init__(self):
        self.data = None
        self.metadata = {}
    
    def load_csv(self, filepath: str, **kwargs) -> pd.DataFrame:
        """Load data from CSV file"""
        self.data = pd.read_csv(filepath, **kwargs)
        self._update_metadata()
        return self.data
    
    def load_json(self, filepath: str, **kwargs) -> pd.DataFrame:
        """Load data from JSON file"""
        self.data = pd.read_json(filepath, **kwargs)
        self._update_metadata()
        return self.data
    
    def load_from_api(self, endpoint: str, params: dict) -> pd.DataFrame:
        """Load data from API endpoint"""
        # API loading logic
        pass
    
    def validate_schema(self, required_columns: list) -> bool:
        """Validate data has required columns"""
        if self.data is None:
            return False
        return all(col in self.data.columns for col in required_columns)
    
    def split_data(self, test_size: float = 0.2, 
                   random_state: int = 42) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Split data into train and test sets"""
        from sklearn.model_selection import train_test_split
        return train_test_split(self.data, test_size=test_size, 
                               random_state=random_state)
    
    def _update_metadata(self):
        """Update dataset metadata"""
        if self.data is not None:
            self.metadata = {
                'rows': len(self.data),
                'columns': len(self.data.columns),
                'column_names': self.data.columns.tolist(),
                'dtypes': self.data.dtypes.astype(str).to_dict()
            }
