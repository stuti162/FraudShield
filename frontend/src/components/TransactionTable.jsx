import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiChevronUp, FiChevronDown, FiEye } from 'react-icons/fi';
import './TransactionTable.css';

const TransactionTable = ({ transactions, onViewDetails }) => {
  const [sortField, setSortField] = useState('timestamp');
  const [sortDirection, setSortDirection] = useState('desc');

  const handleSort = (field) => {
    if (sortField === field) {
      setSortDirection(sortDirection === 'asc' ? 'desc' : 'asc');
    } else {
      setSortField(field);
      setSortDirection('desc');
    }
  };

  const getScoreColor = (score) => {
    if (score > 0.8) return '#ef4444';
    if (score > 0.5) return '#f97316';
    return '#22c55e';
  };

  return (
    <div className="transaction-table-container">
      <table className="transaction-table">
        <thead>
          <tr>
            <th onClick={() => handleSort('id')}>
              Transaction ID
              {sortField === 'id' && (
                sortDirection === 'asc' ? <FiChevronUp /> : <FiChevronDown />
              )}
            </th>
            <th onClick={() => handleSort('amount')}>Amount</th>
            <th onClick={() => handleSort('timestamp')}>Timestamp</th>
            <th onClick={() => handleSort('score')}>Anomaly Score</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {transactions.map((txn) => (
            <motion.tr
              key={txn.id}
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              whileHover={{ backgroundColor: 'rgba(99, 102, 241, 0.05)' }}
            >
              <td>{txn.id}</td>
              <td>${txn.amount.toLocaleString()}</td>
              <td>{txn.timestamp}</td>
              <td>
                <span 
                  className="score-badge"
                  style={{ backgroundColor: getScoreColor(txn.score) }}
                >
                  {(txn.score * 100).toFixed(1)}%
                </span>
              </td>
              <td>
                <span className={`status-badge ${txn.isAnomaly ? 'anomaly' : 'normal'}`}>
                  {txn.isAnomaly ? 'Anomaly' : 'Normal'}
                </span>
              </td>
              <td>
                <button 
                  className="view-btn"
                  onClick={() => onViewDetails(txn.id)}
                >
                  <FiEye /> View
                </button>
              </td>
            </motion.tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default TransactionTable;
