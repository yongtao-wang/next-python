// Centralized API endpoint definitions for backend routes

export const API_PREFIX = '/api/v1'

export const AUTH = {
  LOGIN: `${API_PREFIX}/auth/login`,
  REGISTER: `${API_PREFIX}/auth/register`,
  ME: `${API_PREFIX}/auth/me`,
}

export const USERS = {
  BASE: `${API_PREFIX}/users`,
  // Add more user-related endpoints as needed
}

export const DASHBOARD = {
  BASE: `${API_PREFIX}/dashboard`,
  // Add more dashboard-related endpoints as needed
}
