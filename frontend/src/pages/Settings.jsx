import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiSave, FiRefreshCw } from 'react-icons/fi';
import './Settings.css';

const Settings = () => {
  const [settings, setSettings] = useState({
    apiEndpoint: 'http://localhost:5000',
    refreshInterval: 30,
    alertThreshold: 0.8,
    emailNotifications: true,
    slackNotifications: false,
    darkMode: true,
  });

  const handleSave = () => {
    console.log('Saving settings:', settings);
  };

  return (
    <motion.div
      className="settings-page"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
    >
      <div className="page-header">
        <h1>Settings</h1>
      </div>

      <div className="settings-grid">
        <div className="settings-section">
          <h2>API Configuration</h2>
          <div className="form-group">
            <label>API Endpoint</label>
            <input 
              type="text" 
              value={settings.apiEndpoint}
              onChange={(e) => setSettings({...settings, apiEndpoint: e.target.value})}
            />
          </div>
          <div className="form-group">
            <label>Refresh Interval (seconds)</label>
            <input 
              type="number" 
              value={settings.refreshInterval}
              onChange={(e) => setSettings({...settings, refreshInterval: parseInt(e.target.value)})}
            />
          </div>
        </div>

        <div className="settings-section">
          <h2>Detection Settings</h2>
          <div className="form-group">
            <label>Alert Threshold</label>
            <input 
              type="range" 
              min="0.5" 
              max="0.99" 
              step="0.01"
              value={settings.alertThreshold}
              onChange={(e) => setSettings({...settings, alertThreshold: parseFloat(e.target.value)})}
            />
            <span>{settings.alertThreshold}</span>
          </div>
        </div>

        <div className="settings-section">
          <h2>Notifications</h2>
          <div className="form-group toggle">
            <label>Email Notifications</label>
            <input 
              type="checkbox" 
              checked={settings.emailNotifications}
              onChange={(e) => setSettings({...settings, emailNotifications: e.target.checked})}
            />
          </div>
          <div className="form-group toggle">
            <label>Slack Notifications</label>
            <input 
              type="checkbox" 
              checked={settings.slackNotifications}
              onChange={(e) => setSettings({...settings, slackNotifications: e.target.checked})}
            />
          </div>
        </div>

        <div className="settings-section">
          <h2>Appearance</h2>
          <div className="form-group toggle">
            <label>Dark Mode</label>
            <input 
              type="checkbox" 
              checked={settings.darkMode}
              onChange={(e) => setSettings({...settings, darkMode: e.target.checked})}
            />
          </div>
        </div>
      </div>

      <div className="action-bar">
        <button className="btn-secondary">
          <FiRefreshCw /> Reset to Defaults
        </button>
        <button className="btn-primary" onClick={handleSave}>
          <FiSave /> Save Settings
        </button>
      </div>
    </motion.div>
  );
};

export default Settings;
