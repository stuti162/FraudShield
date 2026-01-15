import React from 'react';
import { motion } from 'framer-motion';
import { FiAlertTriangle, FiClock, FiInfo } from 'react-icons/fi';
import './AlertCard.css';

const severityColors = {
  critical: '#ef4444',
  high: '#f97316',
  medium: '#eab308',
  low: '#22c55e',
};

const AlertCard = ({ alert, onView, onDismiss }) => {
  const { id, transactionId, severity, message, timestamp, score } = alert;

  return (
    <motion.div
      className="alert-card"
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, x: -100 }}
      style={{ borderLeftColor: severityColors[severity] }}
    >
      <div className="alert-header">
        <div className="alert-severity">
          <FiAlertTriangle style={{ color: severityColors[severity] }} />
          <span className="severity-label">{severity.toUpperCase()}</span>
        </div>
        <span className="anomaly-score">Score: {(score * 100).toFixed(1)}%</span>
      </div>
      
      <div className="alert-body">
        <p className="alert-message">{message}</p>
        <p className="transaction-id">Transaction: {transactionId}</p>
      </div>
      
      <div className="alert-footer">
        <div className="alert-time">
          <FiClock />
          <span>{timestamp}</span>
        </div>
        <div className="alert-actions">
          <button onClick={() => onView(id)} className="btn-view">
            <FiInfo /> View
          </button>
          <button onClick={() => onDismiss(id)} className="btn-dismiss">
            Dismiss
          </button>
        </div>
      </div>
    </motion.div>
  );
};

export default AlertCard;
