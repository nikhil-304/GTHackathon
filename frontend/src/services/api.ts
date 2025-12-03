import axios from 'axios';
import type { GenerateResponse } from '../types';

const API_URL = 'http://localhost:8000';

export const api = {
  uploadCSV: async (file: File): Promise<string> => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await axios.post<{ file_id: string }>(`${API_URL}/upload`, formData);
    return response.data.file_id;
  },

  generateReport: async (fileId: string): Promise<GenerateResponse> => {
    const response = await axios.post<GenerateResponse>(`${API_URL}/generate-report`, { file_id: fileId });
    return response.data;
  },

  getDownloadUrl: (filename: string): string => {
    return `${API_URL}/download/${filename}`;
  }
};
