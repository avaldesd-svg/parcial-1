const base = '/api/retos';
const form = document.getElementById('retoForm');
const list = document.getElementById('retosList');
const f_categoria = document.getElementById('f_categoria');
const f_dificultad = document.getElementById('f_dificultad');
const btnFiltrar = document.getElementById('btnFiltrar');
const btnReset = document.getElementById('btnReset');

async function fetchRetos(params = {}) {
  let url = base;
  const qs = new URLSearchParams(params).toString();
  if (qs) url += `?${qs}`;
  const res = await fetch(url);
  return res.json();
}

function render(retos){
  list.innerHTML = '';
  if (!retos || retos.length === 0) { list.innerHTML = '<li class="reto">No hay retos.</li>'; return; }
  retos.forEach(r => {
    const li = document.createElement('li');
    li.className = 'reto';
    li.innerHTML = `
      <div>
        <strong>${r.titulo}</strong>
        <div class="meta">${r.categoria} • ${r.dificultad} • ${r.estado}</div>
        <div>${r.descripcion}</div>
      </div>
      <div class="actions">
        <select data-id="${r.id}" class="selEstado">
          <option ${r.estado==='pendiente'?'selected':''} value="pendiente">pendiente</option>
          <option ${r.estado==='en proceso'?'selected':''} value="en proceso">en proceso</option>
          <option ${r.estado==='completado'?'selected':''} value="completado">completado</option>
        </select>
        <button data-id="${r.id}" class="del">Eliminar</button>
      </div>
    `;
    list.appendChild(li);
  });
  // attach events
  document.querySelectorAll('.del').forEach(b=>{
    b.onclick = async (e)=>{
      const id = e.target.dataset.id;
      if (!confirm('Eliminar reto?')) return;
      await fetch(`${base}/${id}`, { method: 'DELETE' });
      load();
    }
  });
  document.querySelectorAll('.selEstado').forEach(s=>{
    s.onchange = async (e)=>{
      const id = e.target.dataset.id;
      const estado = e.target.value;
      await fetch(`${base}/${id}`, { method:'PATCH', headers:{'Content-Type':'application/json'}, body: JSON.stringify({estado}) });
      load();
    }
  });
}

async function load(){
  const filtros = {};
  if (f_categoria.value) filtros.categoria = f_categoria.value;
  if (f_dificultad.value) filtros.dificultad = f_dificultad.value;
  const retos = await fetchRetos(filtros);
  render(retos);
}

form.onsubmit = async (e) => {
  e.preventDefault();
  const data = {
    titulo: document.getElementById('titulo').value,
    descripcion: document.getElementById('descripcion').value,
    categoria: document.getElementById('categoria').value,
    dificultad: document.getElementById('dificultad').value,
    estado: document.getElementById('estado').value
  };
  await fetch(base, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(data) });
  form.reset();
  load();
}

btnFiltrar.onclick = ()=>load();
btnReset.onclick = ()=>{
  f_categoria.value=''; f_dificultad.value=''; load();
}

// inicial
load();
