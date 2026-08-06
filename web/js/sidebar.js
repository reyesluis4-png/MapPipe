/**
 * MapPipe Sidebar — Librería de transformadores
 * FIX-03: bloquea transformadores no implementados (vector, smallworld)
 */

const TRANSFORMER_CATEGORIES = [
  {
    id: 'raster',
    label: 'Raster',
    icon: '🛰️',
    items: [
      { name: 'Read GeoTIFF', desc: 'Lee archivos .tif', icon: '📁', iconClass: 'icon-reader' },
      { name: 'Write GeoTIFF', desc: 'Escribe archivos .tif', icon: '💾', iconClass: 'icon-writer' },
      { name: 'Reproject', desc: 'Cambia CRS', icon: '🌐', iconClass: 'icon-processor' },
      { name: 'Clip', desc: 'Recorta por geometría', icon: '✂️', iconClass: 'icon-processor' },
      { name: 'Merge', desc: 'Fusiona rasters', icon: '🔀', iconClass: 'icon-processor' },
      { name: 'Calculator', desc: 'Operaciones de bandas', icon: '🧮', iconClass: 'icon-processor' },
      { name: 'Band Selector', desc: 'Selecciona bandas', icon: '🎚️', iconClass: 'icon-processor' },
      { name: 'Contour', desc: 'Líneas de contorno', icon: '〰️', iconClass: 'icon-processor' },
      { name: 'Hillshade', desc: 'Sombreado de relieve', icon: '⛰️', iconClass: 'icon-processor' },
      { name: 'NDVI', desc: 'Índice de vegetación', icon: '🌿', iconClass: 'icon-processor' },
      { name: 'Warp', desc: 'Transformación de malla', icon: '🗺️', iconClass: 'icon-processor' },
      { name: 'Translate', desc: 'Conversión de formato', icon: '🔁', iconClass: 'icon-processor' },
      { name: 'Build VRT', desc: 'Construye VRT virtual', icon: '📐', iconClass: 'icon-processor' },
      { name: 'Resample', desc: 'Cambia resolución', icon: '🔍', iconClass: 'icon-processor' },
      { name: 'Stats', desc: 'Estadísticas por banda', icon: '📊', iconClass: 'icon-processor' },
    ]
  },
  {
    id: 'vector',
    label: 'Vector',
    icon: '📍',
    items: [
      { name: 'Read Shapefile', desc: 'Lee archivos .shp', icon: '📁', iconClass: 'icon-reader' },
      { name: 'Read GeoJSON', desc: 'Lee archivos .geojson', icon: '📁', iconClass: 'icon-reader' },
      { name: 'Read CSV', desc: 'Lee archivos .csv', icon: '📁', iconClass: 'icon-reader' },
      { name: 'Write Shapefile', desc: 'Escribe archivos .shp', icon: '💾', iconClass: 'icon-writer' },
      { name: 'Buffer', desc: 'Zona de influencia', icon: '⭕', iconClass: 'icon-processor' },
      { name: 'Intersect', desc: 'Intersección espacial', icon: '🔷', iconClass: 'icon-processor' },
      { name: 'Union', desc: 'Unión de geometrías', icon: '🔳', iconClass: 'icon-processor' },
      { name: 'Dissolve', desc: 'Disolver atributos', icon: '🧊', iconClass: 'icon-processor' },
      { name: 'Spatial Join', desc: 'Join espacial', icon: '🔗', iconClass: 'icon-processor' },
    ]
  },
  {
    id: 'smallworld',
    label: 'Smallworld',
    icon: '⚡',
    items: [
      { name: 'Read TICS', desc: 'Conexión TICS/VMDS', icon: '📡', iconClass: 'icon-reader', soon: true },
      { name: 'Write TICS', desc: 'Escritura TICS', icon: '💾', iconClass: 'icon-writer', soon: true },
      { name: 'Network Trace', desc: 'Traza de red eléctrica', icon: '🔌', iconClass: 'icon-processor', soon: true },
    ]
  }
];

function renderSidebar() {
  const container = document.getElementById('sidebar');
  container.innerHTML = TRANSFORMER_CATEGORIES.map(cat => `
    <div class="category" data-category="${cat.id}">
      <div class="category-header">
        <span class="category-icon">${cat.icon}</span>
        <span class="category-label">${cat.label}</span>
        <span class="category-toggle">▼</span>
      </div>
      <div class="category-body">
        ${cat.items.map(item => `
          <div class="transformer-item ${item.soon ? 'soon' : ''}" draggable="${item.soon ? 'false' : 'true'}" data-transformer="${item.name}" title="${item.soon ? 'Próximamente — aún no implementado' : ''}">
            <div class="transformer-icon ${item.iconClass}">${item.icon}</div>
            <div class="transformer-info">
              <span class="transformer-name">${item.name}${item.soon ? ' 🔒' : ''}</span>
              <span class="transformer-desc">${item.soon ? 'Próximamente' : item.desc}</span>
            </div>
          </div>
        `).join('')}
      </div>
    </div>
  `).join('');

  // FIX-03c: ignora dragstart en items bloqueados
  document.querySelectorAll('.transformer-item').forEach(item => {
    item.addEventListener('dragstart', e => {
      if (item.classList.contains('soon')) { e.preventDefault(); return; }
      e.dataTransfer.setData('text/plain', item.dataset.transformer);
      item.style.opacity = '0.5';
    });
    item.addEventListener('dragend', () => {
      item.style.opacity = '1';
    });
  });

  // Toggle categorías
  document.querySelectorAll('.category-header').forEach(header => {
    header.addEventListener('click', () => {
      const body = header.nextElementSibling;
      body.classList.toggle('collapsed');
      header.querySelector('.category-toggle').textContent = body.classList.contains('collapsed') ? '▶' : '▼';
    });
  });
}

document.addEventListener('DOMContentLoaded', renderSidebar);
