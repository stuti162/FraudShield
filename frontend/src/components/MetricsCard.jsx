import React from 'react';
import { motion } from 'framer-motion';
import './MetricsCard.css';

const MetricsCard = ({ title, value, change, icon: Icon, color }) => {
  const isPositive = change >= 0;

  return (
    <motion.div
      className="metrics-card"
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      whileHover={{ y: -5, boxShadow: '0 10px 40px rgba(0,0,0,0.15)' }}
    >
      <div className="metrics-icon" style={{ backgroundColor: `${color}20` }}>
        <Icon style={{ color }} />
      </div>
      
      <div className="metrics-content">
        <h3 className="metrics-title">{title}</h3>
        <p className="metrics-value">{value}</p>
        <div className={`metrics-change ${isPositive ? 'positive' : 'negative'}`}>
          <span>{isPositive ? '↑' : '↓'}</span>
          <span>{Math.abs(change)}% from last period</span>
        </div>
      </div>
    </motion.div>
  );
};

export default MetricsCard;
