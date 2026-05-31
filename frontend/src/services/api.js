import axios from 'axios';

const BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: BASE_URL,
  timeout: 60000,
});

export async function analyzeResume(file, jobDescription) {
  const formData = new FormData();
  formData.append('resume', file);
  formData.append('job_description', jobDescription);

  const response = await api.post('/analyze', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  });

  return response.data;
}

export default api;