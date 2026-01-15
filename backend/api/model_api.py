"""
Model API - Endpoints for model management
"""

from flask import Blueprint, request, jsonify
from services.detection_service import DetectionService

model_bp = Blueprint('models', __name__)

@model_bp.route('/list', methods=['GET'])
def list_models():
    """List available detection models"""
    return jsonify({
        'models': [
            {'id': 'isolation_forest', 'name': 'Isolation Forest', 'type': 'statistical'},
            {'id': 'lof', 'name': 'Local Outlier Factor', 'type': 'statistical'},
            {'id': 'one_class_svm', 'name': 'One-Class SVM', 'type': 'statistical'},
            {'id': 'autoencoder', 'name': 'AutoEncoder', 'type': 'deep_learning'},
            {'id': 'vae', 'name': 'Variational AutoEncoder', 'type': 'deep_learning'},
            {'id': 'deep_svdd', 'name': 'Deep SVDD', 'type': 'deep_learning'},
            {'id': 'lscp', 'name': 'LSCP Ensemble', 'type': 'ensemble'},
            {'id': 'xgbod', 'name': 'XGBOD', 'type': 'ensemble'}
        ]
    })

@model_bp.route('/train', methods=['POST'])
def train_model():
    """Train a new model"""
    data = request.json
    model_type = data.get('model_type')
    params = data.get('params', {})
    dataset_id = data.get('dataset_id')
    # Training logic
    return jsonify({'status': 'training_started', 'job_id': 'job_123'})

@model_bp.route('/status/<job_id>', methods=['GET'])
def get_training_status(job_id):
    """Get model training status"""
    return jsonify({'job_id': job_id, 'status': 'completed', 'progress': 100})

@model_bp.route('/config/<model_id>', methods=['GET', 'PUT'])
def model_config(model_id):
    """Get or update model configuration"""
    if request.method == 'GET':
        return jsonify({'model_id': model_id, 'params': {}})
    else:
        return jsonify({'status': 'updated'})
