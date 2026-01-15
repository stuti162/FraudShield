import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { motion } from 'framer-motion';
import { FiShield, FiBell, FiUser, FiSettings } from 'react-icons/fi';
import './Navbar.css';

const Navbar = () => {
  const location = useLocation();

  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <FiShield className="brand-icon" />
        <span className="brand-text">FraudShield</span>
      </div>
      
      <div className="navbar-center">
        <div className="search-container">
          <input 
            type="text" 
            placeholder="Search transactions, alerts..." 
            className="search-input"
          />
        </div>
      </div>
      
      <div className="navbar-actions">
        <motion.button 
          className="nav-icon-btn"
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
        >
          <FiBell />
          <span className="notification-badge">3</span>
        </motion.button>
        
        <motion.button 
          className="nav-icon-btn"
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
        >
          <FiSettings />
        </motion.button>
        
        <div className="user-menu">
          <FiUser className="user-icon" />
          <span>Admin</span>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
