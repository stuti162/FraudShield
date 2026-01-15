import React from 'react';
import { Line } from 'react-chartjs-2';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

const ROCCurve = () => {
  const chartData = {
    labels: [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1],
    datasets: [
      {
        label: 'ROC Curve (AUC = 0.96)',
        data: [0, 0.65, 0.78, 0.85, 0.89, 0.92, 0.94, 0.96, 0.97, 0.99, 1],
        borderColor: 'rgba(99, 102, 241, 1)',
        backgroundColor: 'rgba(99, 102, 241, 0.2)',
        fill: true,
        tension: 0.3,
      },
      {
        label: 'Random Classifier',
        data: [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1],
        borderColor: 'rgba(156, 163, 175, 0.5)',
        borderDash: [5, 5],
        fill: false,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { position: 'bottom' },
    },
    scales: {
      x: { title: { display: true, text: 'False Positive Rate' } },
      y: { title: { display: true, text: 'True Positive Rate' } },
    },
  };

  return (
    <div style={{ height: '250px' }}>
      <Line data={chartData} options={options} />
    </div>
  );
};

export default ROCCurve;
