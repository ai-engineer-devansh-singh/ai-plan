import axios from "axios";

const API_BASE_URL =
  process.env.REACT_APP_API_URL || "http://localhost:5000/api";

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// Add token to requests
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Clear token from localStorage
      localStorage.removeItem("token");
      localStorage.removeItem("user");
      // Dispatch custom event to notify AuthContext
      window.dispatchEvent(new CustomEvent("auth:logout"));
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  register: (data) => api.post("/auth/register", data),
  login: (data) => api.post("/auth/login", data),
};

// Study Plans API
export const studyPlansAPI = {
  create: (data) => api.post("/study-plans", data),
  getAll: (status) => api.get("/study-plans", { params: { status } }),
  getById: (id) => api.get(`/study-plans/${id}`),
  updateTopicStatus: (planId, topicId, status) =>
    api.put(`/study-plans/${planId}/topics/${topicId}/status`, { status }),
};

// Quizzes API
export const quizzesAPI = {
  create: (data) => api.post("/quizzes", data),
  getById: (id) => api.get(`/quizzes/${id}`),
  submit: (id, answers) => api.post(`/quizzes/${id}/submit`, { answers }),
  getAttempts: (limit) => api.get("/quizzes/attempts", { params: { limit } }),
};

// Summarization API
export const summarizationAPI = {
  summarize: (data) => api.post("/summarize", data),
  getHistory: (limit) => api.get("/summarize/history", { params: { limit } }),
};

// Resources API
export const resourcesAPI = {
  getResources: (params) => api.get("/resources", { params }),
};

// Dashboard API
export const dashboardAPI = {
  getDashboard: () => api.get("/dashboard"),
};

export default api;
