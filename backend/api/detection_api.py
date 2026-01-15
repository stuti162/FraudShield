"""
Detection API - Endpoints for anomaly detection
"""

from flask import Blueprint, request, jsonify
from services.detection_service import DetectionService

detection_bp = Blueprint('detection', __name__)
detection_service = DetectionService()

@detection_bp.route('/batch', methods=['POST'])
def batch_detect():
    """Batch anomaly detection endpoint"""
    data = request.json
    transactions = data.get('transactions', [])
    model = data.get('model', 'isolation_forest')
    params = data.get('params', {})
    
    results = detection_service.detect_batch(transactions, model, params)
    return jsonify(results)

@detection_bp.route('/single', methods=['POST'])
def single_detect():
    """Single transaction detection"""
    data = request.json
    result = detection_service.detect_single(data)
    return jsonify(result)

@detection_bp.route('/stream', methods=['POST'])
def stream_detect():
    """Real-time stream detection endpoint"""
    data = request.json
    result = detection_service.detect_stream(data)
    return jsonify(result)

@detection_bp.route('/explain/<transaction_id>', methods=['GET'])
def explain_detection(transaction_id):
    """Get explanation for detected anomaly"""
    explanation = detection_service.get_explanation(transaction_id)
    return jsonify(explanation)
