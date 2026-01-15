import React from 'react';
import './ConfusionMatrix.css';

const ConfusionMatrix = ({ data }) => {
  const matrix = data || {
    tn: 9500,
    fp: 120,
    fn: 80,
    tp: 300,
  };

  const total = matrix.tn + matrix.fp + matrix.fn + matrix.tp;

  return (
    <div className="confusion-matrix">
      <div className="matrix-grid">
        <div className="matrix-header"></div>
        <div className="matrix-header">Predicted Normal</div>
        <div className="matrix-header">Predicted Anomaly</div>
        
        <div className="matrix-label">Actual Normal</div>
        <div className="matrix-cell tn">
          <span className="cell-value">{matrix.tn}</span>
          <span className="cell-percent">({((matrix.tn / total) * 100).toFixed(1)}%)</span>
        </div>
        <div className="matrix-cell fp">
          <span className="cell-value">{matrix.fp}</span>
          <span className="cell-percent">({((matrix.fp / total) * 100).toFixed(1)}%)</span>
        </div>
        
        <div className="matrix-label">Actual Anomaly</div>
        <div className="matrix-cell fn">
          <span className="cell-value">{matrix.fn}</span>
          <span className="cell-percent">({((matrix.fn / total) * 100).toFixed(1)}%)</span>
        </div>
        <div className="matrix-cell tp">
          <span className="cell-value">{matrix.tp}</span>
          <span className="cell-percent">({((matrix.tp / total) * 100).toFixed(1)}%)</span>
        </div>
      </div>
    </div>
  );
};

export default ConfusionMatrix;
