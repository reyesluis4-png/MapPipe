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

/**
 * Inspecciona el esquema de un archivo subido
 * @param {File} file - Archivo a inspeccionar
 * @returns {Promise<Object>} Esquema del dataset
 */
async function inspectSchema(file) {
  const formData = new FormData();
  formData.append('file', file);
  
  // Si es un Shapefile, buscar archivos relacionados en el mismo input
  if (file.name.toLowerCase().endsWith('.shp')) {
    const baseName = file.name.replace('.shp', '');
    // Nota: Esto requiere que el usuario seleccione todos los archivos .shp, .shx, .dbf, .prj juntos
    // En una implementación completa, se manejaría en el frontend la selección múltiple
  }
  
  try {
    const res = await fetch(`${API_BASE}/schema/inspect`, {
      method: 'POST',
      body: formData
    });
    
    if (!res.ok) {
      const error = await res.json();
      throw new Error(error.error || 'Error al inspeccionar esquema');
    }
    
    return await res.json();
  } catch (e) {
    console.error('Error inspecting schema:', e);
    throw e;
  }
}

/**
 * Inspecciona el esquema de un archivo por ruta absoluta
 * @param {string} filepath - Ruta del archivo en el servidor
 * @returns {Promise<Object>} Esquema del dataset
 */
async function inspectSchemaByPath(filepath) {
  try {
    const res = await fetch(`${API_BASE}/schema/inspect-path`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ filepath })
    });
    
    if (!res.ok) {
      const error = await res.json();
      throw new Error(error.error || 'Error al inspeccionar esquema');
    }
    
    return await res.json();
  } catch (e) {
    console.error('Error inspecting schema by path:', e);
    throw e;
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

// Exportar funciones para uso en otros módulos
window.MapPipeAPI = {
  health: apiHealth,
  inspectSchema,
  inspectSchemaByPath
};
