import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { FiActivity, FiAlertTriangle, FiCheckCircle, FiTrendingUp } from 'react-icons/fi';
import MetricsCard from '../components/MetricsCard';
import TransactionTable from '../components/TransactionTable';
import AnomalyScatter from '../charts/AnomalyScatter';
import TimeSeriesChart from '../charts/TimeSeriesChart';
import './Dashboard.css';

const Dashboard = () => {
  const [metrics, setMetrics] = useState({
    totalTransactions: 125432,
    anomaliesDetected: 1247,
    avgProcessingTime: 12,
    modelAccuracy: 96.8,
  });

  const [recentTransactions, setRecentTransactions] = useState([]);

  useEffect(() => {
    // Fetch dashboard data
    // fetchDashboardData();
  }, []);

  return (
    <motion.div
      className="dashboard"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
    >
      <div className="dashboard-header">
        <h1>Dashboard</h1>
        <p>Real-time fraud detection monitoring</p>
      </div>

      <div className="metrics-grid">
        <MetricsCard
          title="Total Transactions"
          value={metrics.totalTransactions.toLocaleString()}
          change={12.5}
          icon={FiActivity}
          color="#6366f1"
        />
        <MetricsCard
          title="Anomalies Detected"
          value={metrics.anomaliesDetected.toLocaleString()}
          change={-8.2}
          icon={FiAlertTriangle}
          color="#ef4444"
        />
        <MetricsCard
          title="Avg Processing Time"
          value={`${metrics.avgProcessingTime}ms`}
          change={-15.3}
          icon={FiTrendingUp}
          color="#22c55e"
        />
        <MetricsCard
          title="Model Accuracy"
          value={`${metrics.modelAccuracy}%`}
          change={2.1}
          icon={FiCheckCircle}
          color="#8b5cf6"
        />
      </div>

      <div className="charts-section">
        <div className="chart-container">
          <h2>Anomaly Distribution</h2>
          <AnomalyScatter />
        </div>
        <div className="chart-container">
          <h2>Detection Trends</h2>
          <TimeSeriesChart />
        </div>
      </div>

      <div className="transactions-section">
        <h2>Recent Transactions</h2>
        <TransactionTable 
          transactions={recentTransactions}
          onViewDetails={(id) => console.log('View:', id)}
        />
      </div>
    </motion.div>
  );
};

export default Dashboard;
