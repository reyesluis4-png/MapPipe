/**
 * MapPipe Properties Panel — Configuración dinámica por transformador
 * Cada transformador tiene su propio esquema de campos (inputs, selects, numbers, etc.)
 */

// Esquemas de propiedades por transformador
const TRANSFORMER_SCHEMAS = {
  // ── Readers ─────────────────────────────────────────────
  "Read GeoTIFF": {
    category: "reader",
    fields: [
      { key: "path", label: "📁 Archivo de entrada", type: "file", accept: ".tif,.tiff", placeholder: "/data/input.tif" },
      { key: "band", label: "Banda (opcional)", type: "number", min: 1, placeholder: "1" },
    ]
  },
  "Read Shapefile": {
    category: "reader",
    fields: [
      { key: "path", label: "📁 Archivo .shp", type: "file", accept: ".shp,.shx,.dbf,.prj", placeholder: "/data/input.shp", multiple: true },
      { key: "encoding", label: "Codificación", type: "select", options: ["UTF-8", "LATIN1", "CP1252"], default: "UTF-8" },
    ],
    onFileChange: async (node, file) => {
      await loadNodeSchema(node, file);
    }
  },
  "Read GeoJSON": {
    category: "reader",
    fields: [
      { key: "path", label: "📁 Archivo .geojson", type: "file", accept: ".geojson,.json", placeholder: "/data/input.geojson" },
    ],
    onFileChange: async (node, file) => {
      await loadNodeSchema(node, file);
    }
  },
  "Read CSV": {
    category: "reader",
    fields: [
      { key: "path", label: "📁 Archivo .csv", type: "file", accept: ".csv", placeholder: "/data/input.csv" },
      { key: "delimiter", label: "Delimitador", type: "select", options: [",", ";", "|", "\\t"], default: "," },
    ],
    onFileChange: async (node, file) => {
      await loadNodeSchema(node, file);
    }
  },
  "Read Excel": {
    category: "reader",
    fields: [
      { key: "path", label: "📁 Archivo Excel", type: "file", accept: ".xlsx,.xls", placeholder: "/data/input.xlsx" },
      { key: "sheet", label: "Hoja", type: "text", placeholder: "Sheet1" },
    ],
    onFileChange: async (node, file) => {
      await loadNodeSchema(node, file);
    }
  },

  // ── Writers ─────────────────────────────────────────────
  "Write GeoTIFF": {
    category: "writer",
    fields: [
      { key: "path", label: "💾 Archivo de salida", type: "file", accept: ".tif,.tiff", placeholder: "/data/output.tif" },
      { key: "compress", label: "Compresión", type: "select", options: ["none", "LZW", "DEFLATE", "JPEG"], default: "LZW" },
      { key: "tiled", label: "Tiled", type: "checkbox", default: true },
    ]
  },
  "Write Shapefile": {
    category: "writer",
    fields: [
      { key: "path", label: "💾 Archivo de salida", type: "file", accept: ".shp", placeholder: "/data/output.shp" },
    ]
  },

  // ── Processors ──────────────────────────────────────────
  "Reproject": {
    category: "processor",
    fields: [
      { key: "crs", label: "CRS destino", type: "text", placeholder: "EPSG:4326", default: "EPSG:4326" },
      { key: "resampling", label: "Método de remuestreo", type: "select", options: ["nearest", "bilinear", "cubic", "lanczos"], default: "bilinear" },
    ]
  },
  "Clip": {
    category: "processor",
    fields: [
      { key: "geometry", label: "Geometría de recorte (GeoJSON)", type: "textarea", rows: 4, placeholder: '{"type":"Polygon","coordinates":[[[...]]]}' },
      { key: "bounds", label: "Bounds [xmin, ymin, xmax, ymax]", type: "text", placeholder: "-80,-40,-60,-20" },
    ]
  },
  "Merge": {
    category: "processor",
    fields: [
      { key: "method", label: "Método de fusión", type: "select", options: ["first", "last", "min", "max", "mean"], default: "first" },
      { key: "nodata", label: "Valor NoData", type: "number", placeholder: "0" },
    ]
  },
  "Calculator": {
    category: "processor",
    fields: [
      { key: "expression", label: "🧮 Expresión", type: "text", placeholder: "(B4 - B3) / (B4 + B3)", default: "B1" },
      { key: "output_type", label: "Tipo de salida", type: "select", options: ["float32", "float64", "int16", "uint8"], default: "float32" },
    ]
  },
  "Band Selector": {
    category: "processor",
    fields: [
      { key: "bands", label: "🎚️ Bandas a seleccionar", type: "text", placeholder: "1,3,4", default: "1" },
    ]
  },
  "Contour": {
    category: "processor",
    fields: [
      { key: "interval", label: "Intervalo de contorno", type: "number", step: "any", placeholder: "10", default: 10 },
      { key: "base", label: "Valor base", type: "number", step: "any", placeholder: "0", default: 0 },
    ]
  },
  "Hillshade": {
    category: "processor",
    fields: [
      { key: "azimuth", label: "Azimut (°)", type: "number", min: 0, max: 360, placeholder: "315", default: 315 },
      { key: "altitude", label: "Altitud del sol (°)", type: "number", min: 0, max: 90, placeholder: "45", default: 45 },
    ]
  },
  "NDVI": {
    category: "processor",
    fields: [
      { key: "red_band", label: "Banda roja (índice)", type: "number", min: 1, placeholder: "3", default: 3 },
      { key: "nir_band", label: "Banda NIR (índice)", type: "number", min: 1, placeholder: "4", default: 4 },
    ]
  },
  "Warp": {
    category: "processor",
    fields: [
      { key: "dst_crs", label: "CRS destino", type: "text", placeholder: "EPSG:4326", default: "EPSG:4326" },
      { key: "resampling", label: "Remuestreo", type: "select", options: ["nearest", "bilinear", "cubic", "lanczos"], default: "bilinear" },
      { key: "resolution", label: "Resolución (unidades CRS)", type: "number", step: "any", placeholder: "10" },
    ]
  },
  "Translate": {
    category: "processor",
    fields: [
      { key: "format", label: "Formato de salida", type: "select", options: ["GTiff", "JPEG", "PNG", "COG"], default: "GTiff" },
      { key: "options", label: "Opciones GDAL (lista)", type: "text", placeholder: "-co COMPRESS=LZW" },
    ]
  },
  "Build VRT": {
    category: "processor",
    fields: [
      { key: "separate", label: "Bandas separadas", type: "checkbox", default: false },
      { key: "resolution", label: "Resolución", type: "select", options: ["highest", "lowest", "average", "user"], default: "average" },
    ]
  },
  "Resample": {
    category: "processor",
    fields: [
      { key: "scale_factor", label: "Scale Factor", type: "number", step: "any", min: 0.01, max: 10, placeholder: "0.5", default: 0.5 },
      { key: "method", label: "Method", type: "select", options: ["nearest", "bilinear", "cubic", "cubicspline", "lanczos", "average", "mode"], default: "nearest" },
    ]
  },
  "Stats": {
    category: "processor",
    fields: [
      { key: "percentiles", label: "Percentiles", type: "text", placeholder: "10,50,90", default: "10,50,90" },
      { key: "approximate", label: "Aproximado", type: "checkbox", default: false },
    ]
  },
};

// Fallback para transformadores sin esquema definido
const GENERIC_SCHEMA = {
  category: "unknown",
  fields: [
    { key: "params", label: "Parámetros avanzados (JSON)", type: "textarea", rows: 6, placeholder: '{"crs": "EPSG:4326", "resolution": 10}' },
  ]
};

function getSchema(name) {
  return TRANSFORMER_SCHEMAS[name] || GENERIC_SCHEMA;
}

function renderProperties(node) {
  const panel = document.getElementById('properties');
  const schema = getSchema(node.name);

  // Header con categoría
  const catColors = { reader: '#3b82f6', writer: '#22c55e', processor: '#a855f7', unknown: '#64748b' };
  const catLabels = { reader: 'READER', writer: 'WRITER', processor: 'PROCESSOR', unknown: 'TRANSFORM' };
  const catColor = catColors[schema.category] || '#64748b';
  const catLabel = catLabels[schema.category] || 'TRANSFORM';

  let fieldsHtml = schema.fields.map(field => renderField(field, node)).join('');

  panel.innerHTML = `
    <h3>⚙️ Propiedades</h3>
    <div class="prop-header">
      <span class="prop-icon">🔧</span>
      <span class="prop-name">${node.name}</span>
    </div>
    <div class="prop-category" style="color:${catColor}">
      <span class="cat-dot" style="background:${catColor}"></span>
      ${catLabel}
    </div>
    <div class="prop-id">ID: ${node.id}</div>
    <div class="prop-sep"></div>
    <div class="prop-fields">
      ${fieldsHtml}
    </div>
    <button id="btn-apply" class="btn-primary">💾 Aplicar cambios</button>
  `;

  // Bind events para file pickers
  panel.querySelectorAll('.file-picker-trigger').forEach(btn => {
    btn.addEventListener('click', e => {
      const input = document.getElementById(e.target.dataset.target);
      if (input) input.click();
    });
  });
  panel.querySelectorAll('input[type="file"]').forEach(input => {
    input.addEventListener('change', async e => {
      const file = e.target.files[0];
      if (file) {
        const textInput = document.getElementById(e.target.dataset.textid);
        if (textInput) textInput.value = `/data/uploads/${file.name}`;
        showToast(`Archivo seleccionado: ${file.name}`);
        
        // Ejecutar callback onFileChange si existe en el schema
        if (schema.onFileChange) {
          try {
            await schema.onFileChange(node, file);
          } catch (err) {
            console.error('Error en onFileChange:', err);
          }
        }
      }
    });
  });

  // Cargar valores existentes
  if (node.params && Object.keys(node.params).length > 0) {
    Object.entries(node.params).forEach(([key, val]) => {
      const el = document.getElementById(`prop-${key}`);
      if (!el) return;
      if (el.type === 'checkbox') {
        el.checked = !!val;
      } else {
        el.value = val;
      }
    });
  }

  // Aplicar
  document.getElementById('btn-apply').addEventListener('click', () => {
    try {
      const newParams = {};
      schema.fields.forEach(field => {
        const el = document.getElementById(`prop-${field.key}`);
        if (!el) return;
        if (field.type === 'checkbox') {
          if (el.checked) newParams[field.key] = true;
        } else if (field.type === 'number') {
          const v = parseFloat(el.value);
          if (!isNaN(v)) newParams[field.key] = v;
        } else if (field.type === 'textarea' && schema === GENERIC_SCHEMA) {
          // JSON genérico
          const raw = el.value.trim();
          if (raw) Object.assign(newParams, JSON.parse(raw));
        } else {
          if (el.value) newParams[field.key] = el.value;
        }
      });
      node.params = newParams;
      showToast('Parámetros guardados');
    } catch (e) {
      showToast('Error: ' + e.message);
    }
  });
}

function renderField(field, node) {
  const val = (node.params && node.params[field.key]) !== undefined ? node.params[field.key] : (field.default !== undefined ? field.default : '');
  const id = `prop-${field.key}`;

  switch (field.type) {
    case 'file':
      return `
        <div class="prop-group">
          <label>${field.label}</label>
          <div class="file-input-wrapper">
            <input type="text" id="${id}" value="${val}" placeholder="${field.placeholder || ''}">
            <button class="btn-browse file-picker-trigger" data-target="${id}-file" title="Seleccionar archivo">📂</button>
          </div>
          <input type="file" id="${id}-file" data-textid="${id}" accept="${field.accept || '*'}" style="display:none">
        </div>
      `;
    case 'select':
      const opts = field.options.map(o => `<option value="${o}" ${o === val ? 'selected' : ''}>${o}</option>`).join('');
      return `
        <div class="prop-group">
          <label>${field.label}</label>
          <select id="${id}">${opts}</select>
        </div>
      `;
    case 'number':
      return `
        <div class="prop-group">
          <label>${field.label}</label>
          <input type="number" id="${id}" value="${val}" step="${field.step || 'any'}" min="${field.min || ''}" max="${field.max || ''}" placeholder="${field.placeholder || ''}">
        </div>
      `;
    case 'checkbox':
      const checked = val ? 'checked' : '';
      return `
        <div class="prop-group prop-checkbox">
          <label>
            <input type="checkbox" id="${id}" ${checked}>
            <span>${field.label}</span>
          </label>
        </div>
      `;
    case 'textarea':
      return `
        <div class="prop-group">
          <label>${field.label}</label>
          <textarea id="${id}" rows="${field.rows || 4}" placeholder="${field.placeholder || ''}">${val}</textarea>
        </div>
      `;
    default: // text
      return `
        <div class="prop-group">
          <label>${field.label}</label>
          <input type="text" id="${id}" value="${val}" placeholder="${field.placeholder || ''}">
        </div>
      `;
  }
}

function showToast(msg) {
  const existing = document.querySelector('.prop-toast');
  if (existing) existing.remove();
  const toast = document.createElement('div');
  toast.className = 'prop-toast';
  toast.textContent = msg;
  document.getElementById('properties').appendChild(toast);
  setTimeout(() => toast.remove(), 2500);
}
