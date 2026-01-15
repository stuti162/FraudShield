# FraudShield: AI-Powered Anomaly Detection Library for Financial Security

<p align="center">
  <img src="docs/images/logo.svg" alt="FraudShield Logo" width="400"/>
</p>

<p align="center">
  <strong>A custom-built anomaly detection library with React dashboard for real-time fraud detection, AML compliance, and financial data integrity monitoring.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python"/>
  <img src="https://img.shields.io/badge/React-18.2-61DAFB.svg" alt="React"/>
  <img src="https://img.shields.io/badge/PyOD_Compatible-1.1.0-green.svg" alt="PyOD"/>
</p>


## 🎯 About This Project

FraudShield is a **custom implementation** of PyOD-compatible anomaly detection algorithms specifically designed for financial fraud detection. Unlike generic libraries, this system is tailored for:

- **Financial Transaction Analysis** - Optimized feature engineering for payment data
- **Real-time Scoring** - Sub-millisecond inference for live transaction streams
- **Explainable Detections** - SHAP-based explanations for regulatory compliance
- **Enterprise Integration** - RESTful APIs with authentication and rate limiting

This project implements core detection algorithms from scratch following PyOD's interface patterns, with a modern React frontend for monitoring, configuration, and alert management.

---

## 🌟 Features

- **Custom Anomaly Detection Library** built from scratch with PyOD-compatible interface
- **15+ Detection Algorithms** including statistical, deep learning, and ensemble methods
- **React Dashboard** for real-time monitoring and alert management
- **RESTful API** for seamless integration with existing financial systems
- **SHAP Explainability** for transparent and auditable detection decisions
- **Batch & Stream Processing** supporting both historical analysis and live feeds
- **AML Compliance Engine** with regulatory reporting capabilities
- **Role-Based Access Control** with enterprise security standards
- **Custom Model Builder** for domain-specific detection pipelines

---

## 📁 Datasets

### Datasets Used in This Project

| Dataset | Records | Features | Fraud Rate | Source |
|---------|---------|----------|------------|--------|
| **Credit Card Fraud Detection** | 284,807 | 30 | 0.172% | [Kaggle](https://www.kaggle.com/mlg-ulb/creditcardfraud) |
| **IEEE-CIS Fraud Detection** | 590,540 | 434 | 3.5% | [Kaggle](https://www.kaggle.com/c/ieee-fraud-detection) |
| **Synthetic Financial Datasets (PaySim)** | 6,362,620 | 11 | 0.13% | [Kaggle](https://www.kaggle.com/ntnu-testimon/paysim1) |
| **Bank Account Fraud (BAF)** | 1,000,000 | 30 | 1.0% | [NeurIPS 2022](https://www.kaggle.com/datasets/sgpjesus/bank-account-fraud-dataset-neurips-2022) |
| **Fraud E-commerce Dataset** | 150,000 | 11 | 10.6% | [Kaggle](https://www.kaggle.com/datasets/vbinh002/fraud-ecommerce) |
| **Banksim Synthetic Dataset** | 594,643 | 10 | 1.2% | [Kaggle](https://www.kaggle.com/datasets/ealaxi/banksim1) |



### Data Preprocessing Pipeline

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ Raw Transactions│───▶│ Missing Value   │───▶│ Feature         │
│ (CSV/JSON/API)  │    │ Handling        │    │ Engineering     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
┌─────────────────┐    ┌─────────────────┐    ┌───────▼─────────┐
│ Model Training  │◀───│ Train/Test      │◀───│ Normalization & │
│ & Evaluation    │    │ Split           │    │ Encoding        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## 📊 Implemented Detection Models

<p align="center">
  <img src="docs/images/models.svg" alt="Anomaly Detection Models" width="900"/>
</p>

### Statistical Methods

#### Isolation Forest
- Tree-based anomaly isolation with contamination control
- Feature importance ranking for detected anomalies
- Configurable tree depth and sampling strategies
- **Use Case**: High-volume transaction screening

#### Local Outlier Factor (LOF)
- Density-based local anomaly detection
- K-nearest neighbors distance computation
- Adaptive threshold configuration
- **Use Case**: Detecting unusual spending patterns

#### One-Class SVM
- Kernel-based boundary learning (RBF, Linear, Polynomial)
- Support vector identification
- Nu parameter optimization for contamination control
- **Use Case**: Account takeover detection

---

### Deep Learning Methods

#### AutoEncoder Networks
- Reconstruction error-based detection
- Configurable encoder/decoder architecture
- Dropout regularization for robustness
- **Use Case**: Complex fraud pattern recognition

#### Variational AutoEncoder (VAE)
- Probabilistic anomaly scoring using ELBO loss
- Latent space representation learning
- KL-divergence monitoring for distribution shift
- **Use Case**: Novel fraud pattern discovery

#### Deep SVDD (Support Vector Data Description)
- Deep one-class classification
- Hypersphere boundary learning in latent space
- End-to-end feature learning
- **Use Case**: Zero-day fraud detection

---

### Ensemble Methods

#### LSCP (Locally Selective Combination in Parallel)
- Dynamic model selection per data region
- Local competence evaluation
- Consensus-based scoring
- **Use Case**: Production deployment with multiple models

#### XGBOD (XGBoost Outlier Detection)
- Gradient boosting with outlier features as input
- Automated feature transformation from base detectors
- Importance ranking for interpretability
- **Use Case**: Semi-supervised fraud detection

---

## 🧩 Project Structure

```
FraudShield/
├── backend/                          # Flask/FastAPI backend
│   ├── app.py                        # Main application entry point
│   ├── config/                       # Configuration management
│   │   ├── settings.py               # Environment settings
│   │   └── logging_config.py         # Logging configuration
│   ├── models/                       # Custom ML model implementations
│   │   ├── base_detector.py          # Abstract base detector class (PyOD interface)
│   │   ├── isolation_forest.py       # Isolation Forest implementation
│   │   ├── local_outlier_factor.py   # LOF implementation
│   │   ├── one_class_svm.py          # One-Class SVM implementation
│   │   ├── autoencoder.py            # AutoEncoder neural network
│   │   ├── vae_detector.py           # Variational AutoEncoder
│   │   ├── deep_svdd.py              # Deep SVDD implementation
│   │   ├── lscp_ensemble.py          # LSCP ensemble method
│   │   ├── xgbod_detector.py         # XGBOD implementation
│   │   └── ensemble_manager.py       # Ensemble orchestration
│   ├── api/                          # API routes
│   │   ├── routes.py                 # Main API endpoints
│   │   ├── detection_api.py          # Detection endpoints
│   │   ├── model_api.py              # Model management endpoints
│   │   └── analytics_api.py          # Analytics endpoints
│   ├── services/                     # Business logic layer
│   │   ├── detection_service.py      # Detection orchestration
│   │   ├── preprocessing_service.py  # Data preprocessing pipeline
│   │   ├── explainability_service.py # SHAP explanations
│   │   └── alert_service.py          # Alert management
│   ├── utils/                        # Utility functions
│   │   ├── data_loader.py            # Data loading utilities
│   │   ├── feature_engineering.py    # Feature engineering for financial data
│   │   ├── metrics.py                # Evaluation metrics (Precision, Recall, AUC)
│   │   └── validators.py             # Input validation
│   └── datasets/                     # Sample datasets & generators
│       ├── credit_card_sample.csv    # Sample credit card transactions
│       ├── wire_transfers.csv        # Wire transfer data
│       └── sample_generator.py       # Synthetic fraud data generator
├── frontend/                         # React frontend application
│   ├── public/                       # Static assets
│   │   ├── index.html                # HTML template
│   │   └── favicon.ico               # App icon
│   └── src/                          # React source code
│       ├── App.js                    # Main React component
│       ├── index.js                  # React entry point
│       ├── api/                      # API communication layer
│       │   ├── apiClient.js          # Axios client with interceptors
│       │   ├── detectionApi.js       # Detection API calls
│       │   └── modelApi.js           # Model management API
│       ├── components/               # Reusable UI components
│       │   ├── Navbar.jsx            # Navigation bar
│       │   ├── Sidebar.jsx           # Side navigation
│       │   ├── AlertCard.jsx         # Alert display card
│       │   ├── MetricsCard.jsx       # KPI metrics display
│       │   ├── TransactionTable.jsx  # Transaction data table
│       │   └── LoadingSpinner.jsx    # Loading indicator
│       ├── pages/                    # Page components
│       │   ├── Dashboard.jsx         # Main dashboard with metrics
│       │   ├── Detection.jsx         # Detection interface
│       │   ├── ModelBuilder.jsx      # Custom model configuration
│       │   ├── Analytics.jsx         # Performance analytics
│       │   ├── Alerts.jsx            # Alert management
│       │   └── Settings.jsx          # System configuration
│       ├── charts/                   # Chart components
│       │   ├── AnomalyScatter.jsx    # Scatter plot for anomalies
│       │   ├── TimeSeriesChart.jsx   # Time series trends
│       │   ├── ConfusionMatrix.jsx   # Confusion matrix display
│       │   ├── ROCCurve.jsx          # ROC curve chart
│       │   └── FeatureImportance.jsx # SHAP feature importance
│       ├── hooks/                    # Custom React hooks
│       │   ├── useDetection.js       # Detection state management
│       │   └── useWebSocket.js       # Real-time updates
│       ├── context/                  # React context providers
│       │   ├── AuthContext.js        # Authentication state
│       │   └── ThemeContext.js       # Theme management
│       └── styles/                   # CSS styles
│           ├── global.css            # Global styles
│           ├── dashboard.css         # Dashboard styles
│           └── components.css        # Component styles
├── docs/                             # Documentation
│   ├── images/                       # Screenshots and diagrams
│   ├── API_REFERENCE.md              # Complete API documentation
│   ├── ARCHITECTURE.md               # System architecture
│   └── MODEL_GUIDE.md                # Model selection guide
├── tests/                            # Test suite
│   ├── unit/                         # Unit tests for models
│   ├── integration/                  # API integration tests
│   └── e2e/                          # End-to-end tests
├── notebooks/                        # Jupyter notebooks for analysis
│   ├── EDA_CreditCard.ipynb          # Exploratory data analysis
│   ├── Model_Comparison.ipynb        # Model benchmarking
│   └── Feature_Engineering.ipynb     # Feature analysis
├── docker/                           # Docker configuration
│   ├── Dockerfile.backend            # Backend container
│   ├── Dockerfile.frontend           # Frontend container
│   └── docker-compose.yml            # Multi-container setup
├── .gitignore                        # Git ignore rules
├── requirements.txt                  # Python dependencies
├── package.json                      # Node.js dependencies
├── DEPLOYMENT.md                     # Deployment guide
├── CONTRIBUTING.md                   # Contribution guidelines
└── LICENSE                           # MIT License
```

---

## 🖼️ Gallery

### Dashboard Overview
<p align="center">
  <img src="docs/images/dashboard.svg" alt="Dashboard" width="900"/>
</p>



### Model Performance Comparison
<p align="center">
  <img src="docs/images/performance.svg" alt="Model Performance" width="900"/>
</p>

---

## 🚀 Setup Instructions

### Prerequisites

- Python 3.9+
- Node.js 16+
- Docker (optional)
- PostgreSQL 13+ (for production)

### Backend Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/stuti162/FraudShield.git
   cd FraudShield
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   .\venv\Scripts\activate  # Windows
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download datasets:**
   ```bash
   # Option 1: Using Kaggle API
   pip install kaggle
   kaggle datasets download -d mlg-ulb/creditcardfraud
   unzip creditcardfraud.zip -d backend/datasets/
   
   # Option 2: Use synthetic data generator
   python backend/datasets/sample_generator.py --samples 100000 --fraud-rate 0.02
   ```

5. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

6. **Start the backend server:**
   ```bash
   cd backend
   python app.py
   ```
   The API will be available at `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```
   The frontend will be available at `http://localhost:3000`

### Docker Setup (Recommended)

```bash
docker-compose up --build
```

---

## 📖 Usage Guide

### Getting Started

1. Open your browser and navigate to `http://localhost:3000`
2. Log in with demo credentials: `admin@fraudshield.com` / `demo123`
3. Upload transaction data or use sample datasets
4. Select detection models and configure parameters
5. Run detection and review results

### Data Input Methods

- **CSV Upload**: Import transaction data in standard CSV format
- **API Integration**: Connect to live transaction streams via REST API
- **Sample Datasets**: Use pre-loaded financial datasets for testing
- **Synthetic Generator**: Generate test data with configurable fraud rates

### Detection Workflow

```
1. Data Upload → 2. Preprocessing → 3. Model Selection → 
4. Parameter Config → 5. Run Detection → 6. Review Results → 7. Export/Alert
```

---

## ⚙️ Algorithm Configuration

### Isolation Forest
| Parameter | Default | Range | Description |
|-----------|---------|-------|-------------|
| n_estimators | 100 | 50-500 | Number of isolation trees |
| contamination | 0.1 | 0.01-0.5 | Expected anomaly ratio |
| max_samples | auto | 1-n | Samples per tree |

### Local Outlier Factor
| Parameter | Default | Range | Description |
|-----------|---------|-------|-------------|
| n_neighbors | 20 | 5-100 | K-nearest neighbors |
| contamination | 0.1 | 0.01-0.5 | Expected anomaly ratio |
| metric | minkowski | various | Distance metric |

### AutoEncoder
| Parameter | Default | Range | Description |
|-----------|---------|-------|-------------|
| hidden_neurons | [64,32,32,64] | - | Layer architecture |
| epochs | 100 | 10-500 | Training epochs |
| learning_rate | 0.001 | 0.0001-0.1 | Optimizer learning rate |

---

## 🔌 API Reference

### Detection Endpoints

```http
POST /api/v1/detect/batch
Content-Type: application/json
Authorization: Bearer <token>

{
  "transactions": [
    {"amount": 150.00, "merchant_category": "retail", "hour": 14, ...},
    {"amount": 5000.00, "merchant_category": "electronics", "hour": 3, ...}
  ],
  "model": "isolation_forest",
  "params": {
    "contamination": 0.05,
    "n_estimators": 150
  }
}
```

### Response Format

```json
{
  "status": "success",
  "count": 1000,
  "anomalies_detected": 12,
  "results": [
    {
      "transaction_id": "TXN001",
      "anomaly_score": 0.89,
      "is_anomaly": true,
      "explanation": {
        "top_features": ["amount", "hour", "merchant_category"],
        "shap_values": {"amount": 0.45, "hour": 0.32, "merchant_category": 0.18}
      }
    }
  ],
  "processing_time_ms": 45,
  "model_used": "isolation_forest"
}
```

See [API_REFERENCE.md](docs/API_REFERENCE.md) for complete documentation.

---

## 📈 Performance Benchmarks

Tested on Credit Card Fraud Dataset (284,807 transactions, 0.172% fraud rate):

| Model | Training Time | Inference (1K txns) | Precision | Recall | F1 Score | AUC-ROC |
|-------|---------------|---------------------|-----------|--------|----------|---------|
| Isolation Forest | 2.3s | 15ms | 0.92 | 0.85 | 0.88 | 0.96 |
| LOF | 1.8s | 45ms | 0.89 | 0.82 | 0.85 | 0.94 |
| One-Class SVM | 8.5s | 25ms | 0.87 | 0.79 | 0.83 | 0.92 |
| AutoEncoder | 45s | 8ms | 0.94 | 0.88 | 0.91 | 0.97 |
| VAE | 52s | 10ms | 0.93 | 0.86 | 0.89 | 0.96 |
| Deep SVDD | 38s | 12ms | 0.91 | 0.84 | 0.87 | 0.95 |
| **Ensemble (LSCP)** | 95s | 35ms | **0.96** | **0.91** | **0.93** | **0.98** |



---





---

## 🧪 Technology Stack

| Layer | Technologies |
|-------|--------------|
| **Frontend** | React 18, Chart.js, D3.js, TailwindCSS, Framer Motion |
| **Backend** | Python 3.9+, Flask/FastAPI, Celery|
| **ML/AI** | Custom PyOD-compatible models, scikit-learn, PyTorch|
| **Database** | PostgreSQL, MongoDB|
| **Deployment** | Docker|

---

## 📚 References

- Zhao, Y., Nasrullah, Z., and Li, Z., 2019. PyOD: A Python Toolbox for Scalable Outlier Detection. JMLR.
- Liu, F.T., Ting, K.M. and Zhou, Z.H., 2008. Isolation Forest. ICDM.
- Breunig, M.M., et al., 2000. LOF: Identifying Density-Based Local Outliers. SIGMOD.
- Ruff, L., et al., 2018. Deep One-Class Classification. ICML.
- Lundberg, S.M. and Lee, S.I., 2017. A Unified Approach to Interpreting Model Predictions. NeurIPS.
- Dal Pozzolo, A., et al., 2015. Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy. IEEE TNNLS.

---

## 👥 Contributors

- [Stuti](https://github.com/stuti162) 
- [Darsh](https://github.com/darshpatel1052)




