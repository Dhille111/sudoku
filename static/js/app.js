function el(tag, cls) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  return e;
}

const boardDiv = document.getElementById('board');
const generateBtn = document.getElementById('generate');
const solveBtn = document.getElementById('solve');
const difficultySel = document.getElementById('difficulty');

let current = [];

function buildGrid(grid) {
  boardDiv.innerHTML = '';
  const table = el('table', 'sudoku');
  for (let r = 0; r < 9; r++) {
    const tr = el('tr');
    for (let c = 0; c < 9; c++) {
      const td = el('td');
      const input = el('input');
      input.type = 'text';
      input.maxLength = 1;
      input.dataset.r = r; input.dataset.c = c;
      input.className = 'cell';
      const v = grid && grid[r] ? grid[r][c] : 0;
      if (v && v !== 0) {
        input.value = v;
        input.disabled = true;
        input.classList.add('given');
      }
      td.appendChild(input);
      tr.appendChild(td);
    }
    table.appendChild(tr);
  }
  boardDiv.appendChild(table);
}

async function generate() {
  const diff = difficultySel.value;
  const res = await fetch(`/api/generate?difficulty=${diff}`);
  const body = await res.json();
  current = body.puzzle;
  buildGrid(current);
}

async function solve() {
  // read grid
  const inputs = document.querySelectorAll('.cell');
  const grid = [];
  for (let r = 0; r < 9; r++) {
    grid[r] = [];
    for (let c = 0; c < 9; c++) {
      const inp = document.querySelector(`input[data-r='${r}'][data-c='${c}']`);
      const v = parseInt(inp.value) || 0;
      grid[r][c] = v;
    }
  }
  const res = await fetch('/api/solve', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({grid})});
  const body = await res.json();
  if (body.solution) {
    buildGrid(body.solution);
  } else {
    alert(body.error || 'Unable to solve');
  }
}

generateBtn.addEventListener('click', generate);
solveBtn.addEventListener('click', solve);

// initial generate
generate();
