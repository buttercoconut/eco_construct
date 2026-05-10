import axios from 'axios';

const API_BASE = process.env.VUE_APP_API_BASE || 'http://localhost:8000/api';

export const fetchEnvironmentImpact = async () => {
  try {
    const response = await axios.get(`${API_BASE}/environment-impact`);
    return response.data;
  } catch (error) {
    console.error('Error fetching environment impact:', error);
    return null;
  }
};
