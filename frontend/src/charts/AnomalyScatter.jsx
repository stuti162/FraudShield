import React from 'react';
import { Scatter } from 'react-chartjs-2';
import { Chart, registerables } from 'chart.js';

Chart.register(...registerables);

const AnomalyScatter = ({ data }) => {
  const chartData = {
    datasets: [
      {
        label: 'Normal',
        data: Array.from({ length: 100 }, () => ({
          x: Math.random() * 100,
          y: Math.random() * 100,
        })),
        backgroundColor: 'rgba(34, 197, 94, 0.6)',
        borderColor: 'rgba(34, 197, 94, 1)',
        pointRadius: 5,
      },
      {
        label: 'Anomaly',
        data: Array.from({ length: 15 }, () => ({
          x: Math.random() * 100,
          y: Math.random() * 100,
        })),
        backgroundColor: 'rgba(239, 68, 68, 0.8)',
        borderColor: 'rgba(239, 68, 68, 1)',
        pointRadius: 8,
      },
    ],
  };

  const options = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { position: 'top' },
      title: { display: false },
    },
    scales: {
      x: { title: { display: true, text: 'Feature 1' } },
      y: { title: { display: true, text: 'Feature 2' } },
    },
  };

  return (
    <div style={{ height: '300px' }}>
      <Scatter data={chartData} options={options} />
    </div>
  );
};

export default AnomalyScatter;
