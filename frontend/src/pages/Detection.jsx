import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiUpload, FiPlay, FiSettings, FiInfo } from 'react-icons/fi';
import './Detection.css';

const Detection = () => {
  const [selectedModel, setSelectedModel] = useState('isolation_forest');
  const [isProcessing, setIsProcessing] = useState(false);
  const [results, setResults] = useState(null);

  const models = [
    { id: 'isolation_forest', name: 'Isolation Forest', type: 'Statistical' },
    { id: 'lof', name: 'Local Outlier Factor', type: 'Statistical' },
    { id: 'autoencoder', name: 'AutoEncoder', type: 'Deep Learning' },
    { id: 'vae', name: 'Variational AutoEncoder', type: 'Deep Learning' },
    { id: 'ensemble', name: 'Ensemble (All Models)', type: 'Ensemble' },
  ];

  const handleFileUpload = (e) => {
    const file = e.target.files[0];
    // Handle file upload
  };

  const runDetection = async () => {
    setIsProcessing(true);
    // Run detection logic
    setTimeout(() => {
      setIsProcessing(false);
      setResults({ anomalies: 15, total: 1000 });
    }, 2000);
  };

  return (
    <motion.div
      className="detection-page"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
    >
      <div className="page-header">
        <h1>Anomaly Detection</h1>
        <p>Upload transaction data and run anomaly detection</p>
      </div>

      <div className="detection-grid">
        <div className="upload-section">
          <h2>Data Input</h2>
          <div className="upload-area">
            <FiUpload className="upload-icon" />
            <p>Drag & drop your CSV file or click to browse</p>
            <input type="file" accept=".csv" onChange={handleFileUpload} />
          </div>
          <div className="sample-data">
            <button className="btn-secondary">Load Sample Data</button>
          </div>
        </div>

        <div className="model-section">
          <h2>Select Model</h2>
          <div className="model-grid">
            {models.map((model) => (
              <motion.div
                key={model.id}
                className={`model-card ${selectedModel === model.id ? 'selected' : ''}`}
                onClick={() => setSelectedModel(model.id)}
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
              >
                <h3>{model.name}</h3>
                <span className="model-type">{model.type}</span>
              </motion.div>
            ))}
          </div>
        </div>

        <div className="config-section">
          <h2>Configuration</h2>
          <div className="config-form">
            <div className="form-group">
              <label>Contamination Rate</label>
              <input type="range" min="0.01" max="0.5" step="0.01" defaultValue="0.1" />
              <span>0.1</span>
            </div>
            <div className="form-group">
              <label>Threshold Strategy</label>
              <select>
                <option value="auto">Automatic</option>
                <option value="percentile">Percentile-based</option>
                <option value="fixed">Fixed Threshold</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      <div className="action-bar">
        <button 
          className="btn-primary"
          onClick={runDetection}
          disabled={isProcessing}
        >
          <FiPlay /> {isProcessing ? 'Processing...' : 'Run Detection'}
        </button>
      </div>

      {results && (
        <motion.div 
          className="results-section"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <h2>Detection Results</h2>
          <div className="results-summary">
            <p>Detected {results.anomalies} anomalies out of {results.total} transactions</p>
          </div>
        </motion.div>
      )}
    </motion.div>
  );
};

export default Detection;
