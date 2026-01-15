"""
Integration tests for Detection API
"""

import pytest
from flask import Flask
from backend.app import app

class TestDetectionAPI:
    
    @pytest.fixture
    def client(self):
        app.config['TESTING'] = True
        with app.test_client() as client:
            yield client
    
    def test_health_check(self, client):
        response = client.get('/health')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'healthy'
    
    def test_batch_detection(self, client):
        payload = {
            'transactions': [
                {'amount': 100, 'hour': 14},
                {'amount': 5000, 'hour': 3}
            ],
            'model': 'isolation_forest',
            'params': {}
        }
        response = client.post('/api/v1/detect/batch', json=payload)
        assert response.status_code == 200
    
    def test_list_models(self, client):
        response = client.get('/api/v1/models/list')
        assert response.status_code == 200
        data = response.get_json()
        assert 'models' in data
    
    def test_invalid_model(self, client):
        payload = {
            'transactions': [],
            'model': 'invalid_model',
            'params': {}
        }
        response = client.post('/api/v1/detect/batch', json=payload)
        assert response.status_code in [400, 422]
