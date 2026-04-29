import axios from 'axios';
import type {
  Trip,
  TripListItem,
  TripPlanRequest,
  PaginatedResponse,
  APIResponse,
} from '@/types';

const API_BASE_URL = '/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const tripApi = {
  createPlan: async (data: TripPlanRequest): Promise<Trip> => {
    const response = await api.post<Trip>('/trips/plan', data);
    return response.data;
  },

  getTrips: async (page: number = 1, pageSize: number = 10): Promise<PaginatedResponse<TripListItem>> => {
    const response = await api.get<PaginatedResponse<TripListItem>>('/trips', {
      params: { page, page_size: pageSize },
    });
    return response.data;
  },

  getTripById: async (id: number): Promise<Trip> => {
    const response = await api.get<Trip>(`/trips/${id}`);
    return response.data;
  },

  deleteTrip: async (id: number): Promise<APIResponse> => {
    const response = await api.delete<APIResponse>(`/trips/${id}`);
    return response.data;
  },

  saveTrip: async (id: number, data: TripPlanRequest): Promise<Trip> => {
    const response = await api.post<Trip>(`/trips/${id}/save`, data);
    return response.data;
  },
};

export default api;
