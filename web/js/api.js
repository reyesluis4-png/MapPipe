/**
 * MapPipe API Client — Comunicación con backend
 */

const API_BASE = window.location.origin.includes('localhost') 
  ? 'http://localhost:5000/api/v1' 
  : '/api/v1';

async function apiHealth() {
  try {
    const res = await fetch(`${API_BASE}/health`);
    return await res.json();
  } catch (e) {
    return { status: 'offline' };
  }
}

// Verificar conexión al cargar
document.addEventListener('DOMContentLoaded', async () => {
  const health = await apiHealth();
  if (health.status !== 'ok') {
    console.warn('MapPipe API no disponible. Ejecuta: python run.py');
  } else {
    console.log(`MapPipe API v${health.version} conectada. Transformadores: ${health.transformers}`);
  }
});
