# FraudShield API Reference

## Base URL

```
Production: https://api.fraudshield.io/v1
Development: http://localhost:5000/api/v1
```

## Authentication

All API requests require authentication using Bearer tokens.

```http
Authorization: Bearer <your_api_token>
```

---

## Detection Endpoints

### Batch Detection

Analyze multiple transactions in a single request.

```http
POST /detect/batch
```

**Request Body:**

```json
{
  "transactions": [
    {
      "transaction_id": "TXN001",
      "amount": 150.00,
      "timestamp": "2024-01-15T14:30:00Z",
      "merchant_category": "retail",
      "account_id": "ACC123",
      "is_online": true
    }
  ],
  "model": "isolation_forest",
  "params": {
    "contamination": 0.05,
    "n_estimators": 100
  }
}
```

**Response:**

```json
{
  "status": "success",
  "count": 100,
  "anomalies_detected": 5,
  "processing_time_ms": 45,
  "results": [
    {
      "transaction_id": "TXN001",
      "anomaly_score": 0.85,
      "is_anomaly": true,
      "confidence": 0.92
    }
  ]
}
```

### Single Transaction Detection

```http
POST /detect/single
```

### Stream Detection

Initialize real-time stream processing.

```http
POST /detect/stream
```

### Get Explanation

Retrieve SHAP-based explanation for a detection.

```http
GET /detect/explain/{transaction_id}
```

---

## Model Endpoints

### List Models

```http
GET /models/list
```

### Train Model

```http
POST /models/train
```

### Get Training Status

```http
GET /models/status/{job_id}
```

---

## Analytics Endpoints

### Get Summary

```http
GET /analytics/summary
```

### Get Trends

```http
GET /analytics/trends?period=7d
```

### Export Report

```http
POST /analytics/export
```

---

## Error Codes

| Code | Description |
|------|-------------|
| 400 | Bad Request - Invalid parameters |
| 401 | Unauthorized - Invalid or missing token |
| 404 | Not Found - Resource not found |
| 429 | Too Many Requests - Rate limit exceeded |
| 500 | Internal Server Error |

---

## Rate Limits

- **Standard**: 1000 requests/hour
- **Batch Detection**: 100 requests/hour (max 10,000 transactions per request)
- **Stream**: 10 concurrent connections
