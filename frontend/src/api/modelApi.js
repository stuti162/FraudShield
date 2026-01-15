import apiClient from './apiClient';

export const modelApi = {
  // List available models
  listModels: async () => {
    const response = await apiClient.get('/models/list');
    return response.data;
  },

  // Train new model
  trainModel: async (modelType, params, datasetId) => {
    const response = await apiClient.post('/models/train', {
      model_type: modelType,
      params,
      dataset_id: datasetId,
    });
    return response.data;
  },

  // Get training status
  getTrainingStatus: async (jobId) => {
    const response = await apiClient.get(`/models/status/${jobId}`);
    return response.data;
  },

  // Get model configuration
  getModelConfig: async (modelId) => {
    const response = await apiClient.get(`/models/config/${modelId}`);
    return response.data;
  },

  // Update model configuration
  updateModelConfig: async (modelId, config) => {
    const response = await apiClient.put(`/models/config/${modelId}`, config);
    return response.data;
  },
};

export default modelApi;
