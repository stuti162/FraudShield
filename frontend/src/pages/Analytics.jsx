import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiDownload, FiCalendar, FiFilter } from 'react-icons/fi';
import ROCCurve from '../charts/ROCCurve';
import ConfusionMatrix from '../charts/ConfusionMatrix';
import FeatureImportance from '../charts/FeatureImportance';
import './Analytics.css';

const Analytics = () => {
  const [dateRange, setDateRange] = useState('7d');
  const [selectedModel, setSelectedModel] = useState('all');

  const performanceMetrics = {
    precision: 0.92,
    recall: 0.88,
    f1Score: 0.90,
    aucRoc: 0.96,
    aucPr: 0.94,
  };

  return (
    <motion.div
      className="analytics-page"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
    >
      <div className="page-header">
        <h1>Analytics & Reporting</h1>
        <div className="header-actions">
          <select 
            value={dateRange} 
            onChange={(e) => setDateRange(e.target.value)}
          >
            <option value="24h">Last 24 Hours</option>
            <option value="7d">Last 7 Days</option>
            <option value="30d">Last 30 Days</option>
            <option value="90d">Last 90 Days</option>
          </select>
          <button className="btn-secondary">
            <FiDownload /> Export Report
          </button>
        </div>
      </div>

      <div className="metrics-summary">
        <div className="metric-item">
          <span className="metric-label">Precision</span>
          <span className="metric-value">{(performanceMetrics.precision * 100).toFixed(1)}%</span>
        </div>
        <div className="metric-item">
          <span className="metric-label">Recall</span>
          <span className="metric-value">{(performanceMetrics.recall * 100).toFixed(1)}%</span>
        </div>
        <div className="metric-item">
          <span className="metric-label">F1 Score</span>
          <span className="metric-value">{(performanceMetrics.f1Score * 100).toFixed(1)}%</span>
        </div>
        <div className="metric-item">
          <span className="metric-label">AUC-ROC</span>
          <span className="metric-value">{(performanceMetrics.aucRoc * 100).toFixed(1)}%</span>
        </div>
      </div>

      <div className="charts-grid">
        <div className="chart-card">
          <h3>ROC Curve</h3>
          <ROCCurve />
        </div>
        <div className="chart-card">
          <h3>Confusion Matrix</h3>
          <ConfusionMatrix />
        </div>
        <div className="chart-card full-width">
          <h3>Feature Importance (SHAP)</h3>
          <FeatureImportance />
        </div>
      </div>
    </motion.div>
  );
};

export default Analytics;
