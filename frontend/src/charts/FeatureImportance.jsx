import React from 'react';
import { Bar } from 'react-chartjs-2';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

const FeatureImportance = ({ data }) => {
  const chartData = {
    labels: [
      'Transaction Amount',
      'Transaction Hour',
      'Account Age',
      'Merchant Category',
      'Distance from Home',
      'Transaction Frequency',
      'Device Type',
      'Is International',
    ],
    datasets: [
      {
        label: 'SHAP Value',
        data: [0.45, 0.32, 0.28, 0.22, 0.18, 0.15, 0.12, 0.08],
        backgroundColor: [
          'rgba(239, 68, 68, 0.8)',
          'rgba(249, 115, 22, 0.8)',
          'rgba(234, 179, 8, 0.8)',
          'rgba(34, 197, 94, 0.8)',
          'rgba(59, 130, 246, 0.8)',
          'rgba(139, 92, 246, 0.8)',
          'rgba(236, 72, 153, 0.8)',
          'rgba(156, 163, 175, 0.8)',
        ],
        borderRadius: 4,
      },
    ],
  };

  const options = {
    indexAxis: 'y',
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { display: false },
    },
    scales: {
      x: { 
        title: { display: true, text: 'Mean |SHAP Value|' },
        beginAtZero: true,
      },
    },
  };

  return (
    <div style={{ height: '300px' }}>
      <Bar data={chartData} options={options} />
    </div>
  );
};

export default FeatureImportance;
