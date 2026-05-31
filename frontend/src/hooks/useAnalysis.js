import { useState, useCallback } from 'react';
import { analyzeResume } from '../services/api';

export function useAnalysis() {
  const [status, setStatus] = useState('idle');
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);
  const [progress, setProgress] = useState(0);

  const analyze = useCallback(async (file, jobDescription) => {
    if (!file) { setError('Please upload a resume'); return; }
    if (!jobDescription.trim()) { setError('Please add job description'); return; }

    setStatus('loading');
    setError(null);
    setProgress(0);

    const timer = setInterval(() => {
      setProgress(p => Math.min(p + 10, 85));
    }, 400);

    try {
      const result = await analyzeResume(file, jobDescription);
      clearInterval(timer);
      setProgress(100);
      setData(result);
      setStatus('success');
    } catch (err) {
      clearInterval(timer);
      setError(err.response?.data?.error || err.message || 'Analysis failed - Check console');
      setStatus('error');
    }
  }, []);

  const reset = useCallback(() => {
    setStatus('idle');
    setData(null);
    setError(null);
    setProgress(0);
  }, []);

  return { status, data, error, progress, analyze, reset };
}