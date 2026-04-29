export interface Activity {
  id: number;
  daily_itinerary_id: number;
  type: 'attraction' | 'transportation' | 'dining' | 'rest';
  title: string;
  description: string | null;
  location: string | null;
  start_time: string | null;
  end_time: string | null;
  duration: string | null;
  cost: number;
  notes: string | null;
  transportation: string | null;
  transport_cost: number;
  order: number;
}

export interface DailyItinerary {
  id: number;
  trip_id: number;
  day_number: number;
  date: string | null;
  activities: Activity[];
}

export interface Trip {
  id: number;
  destination: string;
  days: number;
  budget: number;
  preferences: string | null;
  transportation: string;
  total_cost: number;
  created_at: string;
  updated_at: string;
  daily_itineraries: DailyItinerary[];
}

export interface TripListItem {
  id: number;
  destination: string;
  days: number;
  budget: number;
  total_cost: number;
  transportation: string;
  created_at: string;
}

export interface TripPlanRequest {
  destination: string;
  days: number;
  budget: number;
  preferences?: string;
  transportation: string;
}

export interface PaginatedResponse<T> {
  total: number;
  page: number;
  page_size: number;
  trips: T[];
}

export interface APIResponse {
  success: boolean;
  message: string;
  data?: Record<string, unknown>;
}
