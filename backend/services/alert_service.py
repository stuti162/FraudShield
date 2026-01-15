"""
Alert Service - Alert management and notifications
"""

from typing import List, Dict, Any
from datetime import datetime
from enum import Enum

class AlertSeverity(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class AlertService:
    """Manages anomaly alerts and notifications"""
    
    def __init__(self):
        self.alerts = []
        self.notification_channels = []
    
    def create_alert(self, transaction_id: str, anomaly_score: float,
                     model: str, details: Dict) -> Dict[str, Any]:
        """Create new alert for detected anomaly"""
        severity = self._determine_severity(anomaly_score)
        
        alert = {
            'id': f"alert_{len(self.alerts) + 1}",
            'transaction_id': transaction_id,
            'anomaly_score': anomaly_score,
            'severity': severity.value,
            'model': model,
            'details': details,
            'created_at': datetime.now().isoformat(),
            'status': 'open'
        }
        
        self.alerts.append(alert)
        self._send_notifications(alert)
        
        return alert
    
    def get_alerts(self, status: str = None, 
                   severity: str = None) -> List[Dict]:
        """Get filtered list of alerts"""
        filtered = self.alerts
        if status:
            filtered = [a for a in filtered if a['status'] == status]
        if severity:
            filtered = [a for a in filtered if a['severity'] == severity]
        return filtered
    
    def update_alert(self, alert_id: str, updates: Dict) -> Dict:
        """Update alert status or details"""
        for alert in self.alerts:
            if alert['id'] == alert_id:
                alert.update(updates)
                return alert
        return None
    
    def _determine_severity(self, score: float) -> AlertSeverity:
        """Determine alert severity based on score"""
        if score > 0.95:
            return AlertSeverity.CRITICAL
        elif score > 0.85:
            return AlertSeverity.HIGH
        elif score > 0.7:
            return AlertSeverity.MEDIUM
        return AlertSeverity.LOW
    
    def _send_notifications(self, alert: Dict):
        """Send notifications for new alert"""
        # Notification logic (email, Slack, etc.)
        pass
