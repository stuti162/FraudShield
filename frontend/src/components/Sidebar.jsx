import React from 'react';
import { NavLink } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  FiHome, FiSearch, FiTool, FiBarChart2, 
  FiAlertTriangle, FiSettings, FiDatabase 
} from 'react-icons/fi';
import './Sidebar.css';

const menuItems = [
  { path: '/', icon: FiHome, label: 'Dashboard' },
  { path: '/detection', icon: FiSearch, label: 'Detection' },
  { path: '/model-builder', icon: FiTool, label: 'Model Builder' },
  { path: '/analytics', icon: FiBarChart2, label: 'Analytics' },
  { path: '/alerts', icon: FiAlertTriangle, label: 'Alerts' },
  { path: '/datasets', icon: FiDatabase, label: 'Datasets' },
  { path: '/settings', icon: FiSettings, label: 'Settings' },
];

const Sidebar = () => {
  return (
    <aside className="sidebar">
      <nav className="sidebar-nav">
        {menuItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) => 
              `sidebar-link ${isActive ? 'active' : ''}`
            }
          >
            <motion.div
              className="sidebar-link-content"
              whileHover={{ x: 5 }}
              whileTap={{ scale: 0.98 }}
            >
              <item.icon className="sidebar-icon" />
              <span>{item.label}</span>
            </motion.div>
          </NavLink>
        ))}
      </nav>
      
      <div className="sidebar-footer">
        <div className="system-status">
          <span className="status-indicator online"></span>
          <span>System Online</span>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
