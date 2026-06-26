import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
});

export function fetchTasks() {
  return api.get('/tasks');
}

export function createTask(payload) {
  return api.post('/tasks', payload);
}

export function seedDemoTasks() {
  return api.post('/tasks/seed');
}

export function updateTask(id, payload) {
  return api.put(`/tasks/${id}`, payload);
}

export function deleteTask(id) {
  return api.delete(`/tasks/${id}`);
}

export function fetchHealth() {
  return api.get('/health');
}
