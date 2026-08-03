/**
 * MapPipe Canvas — Diseño visual de pipelines
 * Incluye: drag-drop, menú contextual (conectar/desconectar/eliminar),
 *          y gestión de conexiones entre nodos.
 */

let nodes = [];
let edges = [];
let selectedNode = null;
let connectSource = null;  // nodo origen para modo conexión
let nextId = 1;

const svg = document.getElementById('pipeline-svg');
const nodesGroup = document.getElementById('nodes');
const connectionsGroup = document.getElementById('connections');

// ── Drop desde sidebar ─────────────────────────────────────
document.getElementById('canvas').addEventListener('dragover', e => e.preventDefault());
document.getElementById('canvas').addEventListener('drop', e => {
  e.preventDefault();
  const transformerName = e.dataTransfer.getData('text/plain');
  if (!transformerName) return;
  // Ajustar coordenadas relativas al canvas
  const rect = document.getElementById('canvas').getBoundingClientRect();
  addNode(transformerName, e.clientX - rect.left - 80, e.clientY - rect.top - 25);
});

function addNode(name, x, y) {
  const id = `node-${nextId++}`;
  const node = { id, name, x, y, params: {} };
  nodes.push(node);
  renderNode(node);
  selectNode(node);
}

function renderNode(node) {
  const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
  g.setAttribute('id', node.id);
  g.setAttribute('transform', `translate(${node.x}, ${node.y})`);
  g.setAttribute('class', 'pipeline-node');
  g.style.cursor = 'move';

  // Rectángulo
  const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
  rect.setAttribute('width', '180');
  rect.setAttribute('height', '56');
  rect.setAttribute('rx', '10');
  rect.setAttribute('fill', '#1e293b');
  rect.setAttribute('stroke', '#475569');
  rect.setAttribute('stroke-width', '1.5');
  g.appendChild(rect);

  // Texto nombre
  const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
  text.setAttribute('x', '90');
  text.setAttribute('y', '24');
  text.setAttribute('text-anchor', 'middle');
  text.setAttribute('fill', '#f1f5f9');
  text.setAttribute('font-size', '12');
  text.setAttribute('font-weight', '500');
  text.textContent = node.name;
  g.appendChild(text);

  // Subtexto tipo
  const sub = document.createElementNS('http://www.w3.org/2000/svg', 'text');
  sub.setAttribute('x', '90');
  sub.setAttribute('y', '42');
  sub.setAttribute('text-anchor', 'middle');
  sub.setAttribute('fill', '#94a3b8');
  sub.setAttribute('font-size', '9');
  sub.textContent = node.id;
  g.appendChild(sub);

  // Puerto de entrada (izquierda)
  const inPort = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
  inPort.setAttribute('cx', '0');
  inPort.setAttribute('cy', '28');
  inPort.setAttribute('r', '6');
  inPort.setAttribute('fill', '#3b82f6');
  inPort.setAttribute('class', 'port port-in');
  inPort.setAttribute('title', 'Puerto de entrada');
  g.appendChild(inPort);

  // Puerto de salida (derecha)
  const outPort = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
  outPort.setAttribute('cx', '180');
  outPort.setAttribute('cy', '28');
  outPort.setAttribute('r', '6');
  outPort.setAttribute('fill', '#22c55e');
  outPort.setAttribute('class', 'port port-out');
  outPort.setAttribute('title', 'Puerto de salida — click para conectar');
  g.appendChild(outPort);

  // Eventos
  g.addEventListener('mousedown', e => {
    if (e.button === 0) startDrag(e, node);
  });
  g.addEventListener('click', e => {
    e.stopPropagation();
    if (connectSource && connectSource.id !== node.id) {
      // Modo conexión: click en destino
      addEdge(connectSource.id, node.id);
      exitConnectMode();
    } else {
      selectNode(node);
    }
  });
  g.addEventListener('contextmenu', e => {
    e.preventDefault();
    e.stopPropagation();
    showContextMenu(e, node);
  });

  // Click en puerto de salida para iniciar conexión
  outPort.addEventListener('click', e => {
    e.stopPropagation();
    enterConnectMode(node);
  });

  nodesGroup.appendChild(g);
}

// ── Drag & Drop de nodos ───────────────────────────────────
let dragNode = null;
let dragOffset = { x: 0, y: 0 };

function startDrag(e, node) {
  dragNode = node;
  const rect = document.getElementById('canvas').getBoundingClientRect();
  dragOffset.x = e.clientX - rect.left - node.x;
  dragOffset.y = e.clientY - rect.top - node.y;
}

window.addEventListener('mousemove', e => {
  if (!dragNode) return;
  const rect = document.getElementById('canvas').getBoundingClientRect();
  dragNode.x = e.clientX - rect.left - dragOffset.x;
  dragNode.y = e.clientY - rect.top - dragOffset.y;
  const g = document.getElementById(dragNode.id);
  g.setAttribute('transform', `translate(${dragNode.x}, ${dragNode.y})`);
  renderEdges();
});

window.addEventListener('mouseup', () => { dragNode = null; });

// ── Selección de nodos ─────────────────────────────────────
function selectNode(node) {
  selectedNode = node;
  document.querySelectorAll('.pipeline-node rect').forEach(r => {
    r.setAttribute('stroke', '#475569');
    r.setAttribute('stroke-width', '1.5');
  });
  const g = document.getElementById(node.id);
  if (g) {
    g.querySelector('rect').setAttribute('stroke', '#60a5fa');
    g.querySelector('rect').setAttribute('stroke-width', '2.5');
  }
  renderProperties(node);
}

// ── Conexiones (edges) ─────────────────────────────────────
function addEdge(fromId, toId) {
  // Evitar duplicados y auto-conexiones
  if (fromId === toId) return;
  const exists = edges.some(e => e.from === fromId && e.to === toId);
  if (exists) return;
  edges.push({ from: fromId, to: toId });
  renderEdges();
}

function removeEdgesForNode(nodeId) {
  edges = edges.filter(e => e.from !== nodeId && e.to !== nodeId);
  renderEdges();
}

function renderEdges() {
  connectionsGroup.innerHTML = '';
  edges.forEach(edge => {
    const from = nodes.find(n => n.id === edge.from);
    const to = nodes.find(n => n.id === edge.to);
    if (!from || !to) return;
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    const x1 = from.x + 180, y1 = from.y + 28;
    const x2 = to.x, y2 = to.y + 28;
    const cp1x = x1 + 60, cp1y = y1;
    const cp2x = x2 - 60, cp2y = y2;
    path.setAttribute('d', `M ${x1} ${y1} C ${cp1x} ${cp1y}, ${cp2x} ${cp2y}, ${x2} ${y2}`);
    path.setAttribute('stroke', '#64748b');
    path.setAttribute('stroke-width', '2');
    path.setAttribute('fill', 'none');
    path.setAttribute('marker-end', 'url(#arrowhead)');
    path.style.pointerEvents = 'stroke';
    path.addEventListener('contextmenu', e => {
      e.preventDefault();
      showEdgeContextMenu(e, edge);
    });
    connectionsGroup.appendChild(path);
  });
}

// ── Modo conexión ──────────────────────────────────────────
function enterConnectMode(sourceNode) {
  connectSource = sourceNode;
  document.body.classList.add('connect-mode');
  document.querySelectorAll('.port-out').forEach(p => {
    if (p.parentElement.id === sourceNode.id) {
      p.setAttribute('fill', '#f59e0b'); // naranja = origen activo
    }
  });
  showToast(`Modo conexión: selecciona el nodo destino para "${sourceNode.name}"`);
}

function exitConnectMode() {
  connectSource = null;
  document.body.classList.remove('connect-mode');
  document.querySelectorAll('.port-out').forEach(p => p.setAttribute('fill', '#22c55e'));
}

// ── Menú contextual de NODOS ───────────────────────────────
function showContextMenu(e, node) {
  hideContextMenus();
  const menu = document.createElement('div');
  menu.className = 'context-menu';
  menu.style.left = e.clientX + 'px';
  menu.style.top = e.clientY + 'px';
  menu.innerHTML = `
    <div class="ctx-item" data-action="connect"><span>🔗</span> Conectar desde aquí</div>
    <div class="ctx-item" data-action="disconnect"><span>✂️</span> Desconectar todo</div>
    <div class="ctx-sep"></div>
    <div class="ctx-item ctx-danger" data-action="delete"><span>🗑️</span> Eliminar nodo</div>
  `;
  document.body.appendChild(menu);

  menu.querySelectorAll('.ctx-item').forEach(item => {
    item.addEventListener('click', () => {
      const action = item.dataset.action;
      if (action === 'connect') enterConnectMode(node);
      if (action === 'disconnect') { removeEdgesForNode(node.id); renderEdges(); }
      if (action === 'delete') deleteNode(node);
      hideContextMenus();
    });
  });
}

// ── Menú contextual de EDGES ───────────────────────────────
function showEdgeContextMenu(e, edge) {
  hideContextMenus();
  const menu = document.createElement('div');
  menu.className = 'context-menu';
  menu.style.left = e.clientX + 'px';
  menu.style.top = e.clientY + 'px';
  menu.innerHTML = `
    <div class="ctx-item ctx-danger" data-action="delete-edge"><span>✂️</span> Eliminar conexión</div>
  `;
  document.body.appendChild(menu);

  menu.querySelector('.ctx-item').addEventListener('click', () => {
    edges = edges.filter(e => !(e.from === edge.from && e.to === edge.to));
    renderEdges();
    hideContextMenus();
  });
}

function hideContextMenus() {
  document.querySelectorAll('.context-menu').forEach(m => m.remove());
}

function deleteNode(node) {
  removeEdgesForNode(node.id);
  const g = document.getElementById(node.id);
  if (g) g.remove();
  nodes = nodes.filter(n => n.id !== node.id);
  if (selectedNode && selectedNode.id === node.id) {
    selectedNode = null;
    document.getElementById('properties').innerHTML = `
      <h3>⚙️ Propiedades</h3>
      <p class="empty-state">Selecciona un nodo para configurar sus parámetros.</p>
    `;
  }
}

// Cerrar menús al clickar fuera
window.addEventListener('click', () => hideContextMenus());

// ── Toast / notificaciones ─────────────────────────────────
function showToast(msg) {
  const existing = document.querySelector('.canvas-toast');
  if (existing) existing.remove();
  const toast = document.createElement('div');
  toast.className = 'canvas-toast';
  toast.textContent = msg;
  document.getElementById('canvas').appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

// ── Botones de toolbar ─────────────────────────────────────
document.getElementById('btn-new').addEventListener('click', () => {
  nodes = []; edges = []; nextId = 1; connectSource = null;
  nodesGroup.innerHTML = ''; connectionsGroup.innerHTML = '';
  document.getElementById('properties').innerHTML = `
    <h3>⚙️ Propiedades</h3>
    <p class="empty-state">Selecciona un nodo para configurar sus parámetros.</p>
  `;
});

document.getElementById('btn-run').addEventListener('click', async () => {
  if (nodes.length === 0) return showToast('Pipeline vacío. Agrega nodos primero.');
  const pipeline = {
    name: 'pipeline_' + Date.now(),
    nodes: nodes.map(n => ({ id: n.id, transformer: n.name, params: n.params })),
    edges: edges
  };
  try {
    const res = await fetch('/api/v1/pipelines', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(pipeline)
    });
    const data = await res.json();
    showToast(`Pipeline creado: ${data.id}`);
  } catch (e) {
    showToast('Error de conexión con el servidor. ¿Está corriendo run.py?');
  }
});
