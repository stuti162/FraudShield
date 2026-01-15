import apiClient from './apiClient';

export const detectionApi = {
  // Batch detection
  detectBatch: async (transactions, model, params) => {
    const response = await apiClient.post('/detect/batch', {
      transactions,
      model,
      params,
    });
    return response.data;
  },

  // Single transaction detection
  detectSingle: async (transaction) => {
    const response = await apiClient.post('/detect/single', transaction);
    return response.data;
  },

  // Stream detection initialization
  initStream: async (config) => {
    const response = await apiClient.post('/detect/stream', config);
    return response.data;
  },

  // Get explanation for detection
  getExplanation: async (transactionId) => {
    const response = await apiClient.get(`/detect/explain/${transactionId}`);
    return response.data;
  },
};

export default detectionApi;
