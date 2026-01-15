"""
AutoEncoder Detector
Deep learning-based anomaly detection using reconstruction error
"""

import numpy as np
import tensorflow as tf
from tensorflow import keras
from .base_detector import BaseDetector

class AutoEncoderDetector(BaseDetector):
    """
    AutoEncoder for anomaly detection.
    Detects anomalies based on reconstruction error.
    """
    
    def __init__(self, hidden_neurons=[64, 32, 32, 64], 
                 epochs=100, batch_size=32, learning_rate=0.001,
                 contamination=0.1):
        super().__init__(contamination)
        self.hidden_neurons = hidden_neurons
        self.epochs = epochs
        self.batch_size = batch_size
        self.learning_rate = learning_rate
        self.model = None
        self.history = None
    
    def _build_model(self, input_dim):
        """Build autoencoder architecture"""
        inputs = keras.Input(shape=(input_dim,))
        x = inputs
        
        # Encoder
        for neurons in self.hidden_neurons[:len(self.hidden_neurons)//2]:
            x = keras.layers.Dense(neurons, activation='relu')(x)
            x = keras.layers.Dropout(0.2)(x)
        
        # Decoder
        for neurons in self.hidden_neurons[len(self.hidden_neurons)//2:]:
            x = keras.layers.Dense(neurons, activation='relu')(x)
        
        outputs = keras.layers.Dense(input_dim, activation='linear')(x)
        
        self.model = keras.Model(inputs, outputs)
        self.model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=self.learning_rate),
            loss='mse'
        )
    
    def fit(self, X, y=None):
        """Train the autoencoder"""
        X_scaled = self.scaler.fit_transform(X)
        self._build_model(X_scaled.shape[1])
        
        self.history = self.model.fit(
            X_scaled, X_scaled,
            epochs=self.epochs,
            batch_size=self.batch_size,
            validation_split=0.1,
            verbose=0
        )
        
        self.decision_scores_ = self._compute_reconstruction_error(X_scaled)
        self._set_threshold(self.decision_scores_)
        self._fitted = True
        return self
    
    def decision_function(self, X):
        """Compute reconstruction error as anomaly score"""
        X_scaled = self.scaler.transform(X)
        return self._compute_reconstruction_error(X_scaled)
    
    def _compute_reconstruction_error(self, X):
        """Calculate MSE reconstruction error"""
        reconstructed = self.model.predict(X, verbose=0)
        return np.mean(np.power(X - reconstructed, 2), axis=1)
