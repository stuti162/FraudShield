import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiPlus, FiTrash2, FiSave, FiPlay } from 'react-icons/fi';
import './ModelBuilder.css';

const ModelBuilder = () => {
  const [modelConfig, setModelConfig] = useState({
    name: '',
    baseModels: [],
    combineMethod: 'average',
    preprocessing: [],
  });

  const availableModels = [
    { id: 'iforest', name: 'Isolation Forest' },
    { id: 'lof', name: 'Local Outlier Factor' },
    { id: 'ocsvm', name: 'One-Class SVM' },
    { id: 'ae', name: 'AutoEncoder' },
    { id: 'vae', name: 'VAE' },
  ];

  const preprocessingOptions = [
    { id: 'scale', name: 'Standard Scaling' },
    { id: 'normalize', name: 'Normalization' },
    { id: 'pca', name: 'PCA Reduction' },
    { id: 'feature_eng', name: 'Feature Engineering' },
  ];

  return (
    <motion.div
      className="model-builder-page"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
    >
      <div className="page-header">
        <h1>Custom Model Builder</h1>
        <p>Create and configure custom anomaly detection pipelines</p>
      </div>

      <div className="builder-grid">
        <div className="builder-panel">
          <h2>Model Configuration</h2>
          
          <div className="form-group">
            <label>Model Name</label>
            <input 
              type="text" 
              placeholder="My Custom Model"
              value={modelConfig.name}
              onChange={(e) => setModelConfig({...modelConfig, name: e.target.value})}
            />
          </div>

          <div className="form-group">
            <label>Base Detectors</label>
            <div className="checkbox-grid">
              {availableModels.map((model) => (
                <label key={model.id} className="checkbox-item">
                  <input type="checkbox" />
                  <span>{model.name}</span>
                </label>
              ))}
            </div>
          </div>

          <div className="form-group">
            <label>Combination Method</label>
            <select 
              value={modelConfig.combineMethod}
              onChange={(e) => setModelConfig({...modelConfig, combineMethod: e.target.value})}
            >
              <option value="average">Average</option>
              <option value="max">Maximum</option>
              <option value="weighted">Weighted</option>
              <option value="voting">Voting</option>
            </select>
          </div>

          <div className="form-group">
            <label>Preprocessing Pipeline</label>
            <div className="checkbox-grid">
              {preprocessingOptions.map((opt) => (
                <label key={opt.id} className="checkbox-item">
                  <input type="checkbox" />
                  <span>{opt.name}</span>
                </label>
              ))}
            </div>
          </div>
        </div>

        <div className="preview-panel">
          <h2>Pipeline Preview</h2>
          <div className="pipeline-viz">
            <div className="pipeline-node">Input Data</div>
            <div className="pipeline-arrow">↓</div>
            <div className="pipeline-node">Preprocessing</div>
            <div className="pipeline-arrow">↓</div>
            <div className="pipeline-node">Detectors</div>
            <div className="pipeline-arrow">↓</div>
            <div className="pipeline-node">Ensemble</div>
            <div className="pipeline-arrow">↓</div>
            <div className="pipeline-node">Output</div>
          </div>
        </div>
      </div>

      <div className="action-bar">
        <button className="btn-secondary">
          <FiTrash2 /> Reset
        </button>
        <button className="btn-secondary">
          <FiSave /> Save Model
        </button>
        <button className="btn-primary">
          <FiPlay /> Train & Test
        </button>
      </div>
    </motion.div>
  );
};

export default ModelBuilder;
