import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FiFilter, FiBell, FiCheck, FiX } from 'react-icons/fi';
import AlertCard from '../components/AlertCard';
import './Alerts.css';

const Alerts = () => {
  const [filter, setFilter] = useState('all');
  const [alerts, setAlerts] = useState([
    {
      id: 'alert_001',
      transactionId: 'TXN_12345',
      severity: 'critical',
      message: 'Unusual transaction amount detected - $45,000 wire transfer',
      timestamp: '2 minutes ago',
      score: 0.98,
    },
    {
      id: 'alert_002',
      transactionId: 'TXN_12346',
      severity: 'high',
      message: 'Multiple transactions from new device in short time period',
      timestamp: '15 minutes ago',
      score: 0.87,
    },
    {
      id: 'alert_003',
      transactionId: 'TXN_12347',
      severity: 'medium',
      message: 'Transaction outside normal business hours',
      timestamp: '1 hour ago',
      score: 0.72,
    },
  ]);

  const handleDismiss = (id) => {
    setAlerts(alerts.filter(alert => alert.id !== id));
  };

  const handleView = (id) => {
    console.log('View alert:', id);
  };

  const filteredAlerts = filter === 'all' 
    ? alerts 
    : alerts.filter(a => a.severity === filter);

  return (
    <motion.div
      className="alerts-page"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
    >
      <div className="page-header">
        <h1>Alert Management</h1>
        <div className="alert-stats">
          <span className="stat critical">{alerts.filter(a => a.severity === 'critical').length} Critical</span>
          <span className="stat high">{alerts.filter(a => a.severity === 'high').length} High</span>
          <span className="stat medium">{alerts.filter(a => a.severity === 'medium').length} Medium</span>
        </div>
      </div>

      <div className="filter-bar">
        <FiFilter />
        <button 
          className={filter === 'all' ? 'active' : ''}
          onClick={() => setFilter('all')}
        >All</button>
        <button 
          className={filter === 'critical' ? 'active' : ''}
          onClick={() => setFilter('critical')}
        >Critical</button>
        <button 
          className={filter === 'high' ? 'active' : ''}
          onClick={() => setFilter('high')}
        >High</button>
        <button 
          className={filter === 'medium' ? 'active' : ''}
          onClick={() => setFilter('medium')}
        >Medium</button>
      </div>

      <div className="alerts-list">
        <AnimatePresence>
          {filteredAlerts.map((alert) => (
            <AlertCard
              key={alert.id}
              alert={alert}
              onView={handleView}
              onDismiss={handleDismiss}
            />
          ))}
        </AnimatePresence>
        
        {filteredAlerts.length === 0 && (
          <div className="no-alerts">
            <FiCheck className="check-icon" />
            <p>No alerts to display</p>
          </div>
        )}
      </div>
    </motion.div>
  );
};

export default Alerts;
