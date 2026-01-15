import { useState, useEffect, useCallback } from 'react';
import detectionApi from '../api/detectionApi';

export const useDetection = () => {
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [results, setResults] = useState(null);

  const detectBatch = useCallback(async (transactions, model, params) => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await detectionApi.detectBatch(transactions, model, params);
      setResults(response);
      return response;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setIsLoading(false);
    }
  }, []);

  const getExplanation = useCallback(async (transactionId) => {
    try {
      return await detectionApi.getExplanation(transactionId);
    } catch (err) {
      setError(err.message);
      throw err;
    }
  }, []);

  return { isLoading, error, results, detectBatch, getExplanation };
};

export default useDetection;
