<script>
  import { onMount } from 'svelte';
  
  // Cell states with colors
  const CellState = {
    EMPTY: { symbol: '', color: '#1a1a2e', name: 'Empty' },
    CREATIVE: { symbol: '●', color: '#a855f7', name: 'Creative (●●●●)' },
    ANALYTIC: { symbol: '⊥', color: '#3b82f6', name: 'Analytic (⊥⊥⊥⊥)' },
    SUPERPOSITION: { symbol: '◑', color: '#22c55e', name: 'Superposition (◑◑◑◑)' },
    LIFE_FORCE: { symbol: 'φ', color: '#f472b6', name: 'Life Force (φ●◑∞)' },
    CANCER: { symbol: '⚠', color: '#ef4444', name: 'Cancer (refuses to die!)' },
  };
  
  // Collapse resistance by state
  const collapseResistance = {
    EMPTY: 0,
    SUPERPOSITION: 0.3,
    ANALYTIC: 0.5,
    CREATIVE: 0.7,
    LIFE_FORCE: 0.95,
    CANCER: 0.99, // Cancer REFUSES to collapse!
  };
  
  // Config
  let width = 40;
  let height = 30;
  let cellSize = 16;
  let running = false;
  let generation = 0;
  let speed = 150; // ms between generations
  let quantumMode = true;
  let selectedTool = 'CREATIVE';
  let showInfo = true;
  
  // Grid state
  let cells = [];
  
  // Stats
  let aliveCount = 0;
  let cancerCount = 0;
  
  // Canvas
  let canvas;
  let ctx;
  
  // Initialize grid
  function initGrid() {
    cells = [];
    for (let y = 0; y < height; y++) {
      const row = [];
      for (let x = 0; x < width; x++) {
        row.push({
          state: 'EMPTY',
          observationCount: 0,
          observationAware: false,
          amplitudes: { CREATIVE: 0, ANALYTIC: 0, SUPERPOSITION: 0, LIFE_FORCE: 0, EMPTY: 1, CANCER: 0 }
        });
      }
      cells.push(row);
    }
    generation = 0;
    updateStats();
  }
  
  // Get cell (with wrapping)
  function getCell(x, y) {
    x = ((x % width) + width) % width;
    y = ((y % height) + height) % height;
    return cells[y][x];
  }
  
  // Set cell state
  function setCell(x, y, state) {
    const cell = getCell(x, y);
    cell.state = state;
    cell.observationCount = 0;
    cell.observationAware = false;
    if (state === 'SUPERPOSITION') {
      cell.amplitudes = { CREATIVE: 0.5, ANALYTIC: 0.3, SUPERPOSITION: 0, LIFE_FORCE: 0.2, EMPTY: 0, CANCER: 0 };
    } else {
      cell.amplitudes = { CREATIVE: 0, ANALYTIC: 0, SUPERPOSITION: 0, LIFE_FORCE: 0, EMPTY: 0, CANCER: 0 };
      cell.amplitudes[state] = 1;
    }
  }
  
  // Observe a cell (may trigger collapse!)
  function observe(cell, gentle = true) {
    cell.observationCount++;
    if (!gentle) cell.observationAware = true;
    
    // Calculate collapse probability
    if (cell.state === 'EMPTY') return cell.state;
    
    // CANCER CELLS IGNORE COLLAPSE! This is the key difference!
    if (cell.state === 'CANCER') return cell.state;
    
    const basePressure = 0.1 * cell.observationCount;
    const resistance = collapseResistance[cell.state] || 0;
    const awarenessMult = cell.observationAware ? 3.0 : 1.0;
    const collapseProb = basePressure * awarenessMult * (1 - resistance);
    
    if (Math.random() < Math.min(collapseProb, 0.99)) {
      // Collapse!
      if (cell.observationAware) {
        cell.state = 'EMPTY'; // Heisenberg death!
      } else {
        // Sample from amplitudes
        const total = Object.values(cell.amplitudes).reduce((a, b) => a + b, 0);
        if (total > 0) {
          let r = Math.random() * total;
          for (const [state, amp] of Object.entries(cell.amplitudes)) {
            r -= amp;
            if (r <= 0) {
              cell.state = state;
              break;
            }
          }
        }
      }
    }
    
    return cell.state;
  }
  
  // Count alive neighbors (this OBSERVES them!)
  function countNeighbors(x, y, gentle = true) {
    let count = 0;
    let cancerNearby = 0;
    for (let dy = -1; dy <= 1; dy++) {
      for (let dx = -1; dx <= 1; dx++) {
        if (dx === 0 && dy === 0) continue;
        const neighbor = getCell(x + dx, y + dy);
        const state = observe(neighbor, gentle);
        if (state !== 'EMPTY') count++;
        if (state === 'CANCER') cancerNearby++;
      }
    }
    return { count, cancerNearby };
  }
  
  // Step simulation
  function step() {
    const nextCells = [];
    
    for (let y = 0; y < height; y++) {
      const row = [];
      for (let x = 0; x < width; x++) {
        const cell = cells[y][x];
        const { count: neighbors, cancerNearby } = countNeighbors(x, y, quantumMode);
        
        let nextState = 'EMPTY';
        let nextAmplitudes = { CREATIVE: 0, ANALYTIC: 0, SUPERPOSITION: 0, LIFE_FORCE: 0, EMPTY: 1, CANCER: 0 };
        
        if (cell.state === 'CANCER') {
          // CANCER: Ignores normal death rules!
          // Only dies if surrounded by φ●◑∞ (immune response)
          const lifeForceNearby = countLifeForceNeighbors(x, y);
          if (lifeForceNearby >= 5) {
            // Immune system wins!
            nextState = 'EMPTY';
          } else if (neighbors < 8) {
            // Cancer survives AND might spread!
            nextState = 'CANCER';
            // Spread to a random empty neighbor?
            if (Math.random() < 0.1 && neighbors < 6) {
              spreadCancer(x, y);
            }
          } else {
            nextState = 'CANCER'; // Even overcrowding doesn't kill it easily
          }
        } else if (cell.state !== 'EMPTY') {
          // Normal alive cell
          if (neighbors === 2 || neighbors === 3) {
            // Survival!
            if (quantumMode && cell.observationAware) {
              // Heisenberg death
              nextState = 'EMPTY';
            } else {
              nextState = cell.state;
              nextAmplitudes = { ...cell.amplitudes };
            }
            
            // Cancer nearby might infect! (mutation)
            if (cancerNearby > 0 && Math.random() < 0.05 * cancerNearby) {
              nextState = 'CANCER';
            }
          } else {
            // Death by loneliness or overcrowding
            nextState = 'EMPTY';
          }
        } else {
          // Dead cell - might be born
          if (neighbors === 3) {
            if (cancerNearby >= 2 && Math.random() < 0.3) {
              // Born as cancer if cancer nearby!
              nextState = 'CANCER';
            } else if (quantumMode) {
              nextState = 'SUPERPOSITION';
              nextAmplitudes = { CREATIVE: 0.5, ANALYTIC: 0.3, SUPERPOSITION: 0, LIFE_FORCE: 0.2, EMPTY: 0, CANCER: 0 };
            } else {
              nextState = 'CREATIVE';
            }
          }
        }
        
        row.push({
          state: nextState,
          observationCount: 0,
          observationAware: false,
          amplitudes: nextAmplitudes
        });
      }
      nextCells.push(row);
    }
    
    cells = nextCells;
    generation++;
    updateStats();
  }
  
  // Count life force neighbors specifically
  function countLifeForceNeighbors(x, y) {
    let count = 0;
    for (let dy = -1; dy <= 1; dy++) {
      for (let dx = -1; dx <= 1; dx++) {
        if (dx === 0 && dy === 0) continue;
        if (getCell(x + dx, y + dy).state === 'LIFE_FORCE') count++;
      }
    }
    return count;
  }
  
  // Spread cancer to nearby empty cell
  function spreadCancer(x, y) {
    const dirs = [[-1,0], [1,0], [0,-1], [0,1], [-1,-1], [1,-1], [-1,1], [1,1]];
    const shuffled = dirs.sort(() => Math.random() - 0.5);
    for (const [dx, dy] of shuffled) {
      const neighbor = getCell(x + dx, y + dy);
      if (neighbor.state === 'EMPTY') {
        neighbor.state = 'CANCER';
        return;
      }
    }
  }
  
  // Update stats
  function updateStats() {
    aliveCount = 0;
    cancerCount = 0;
    for (const row of cells) {
      for (const cell of row) {
        if (cell.state !== 'EMPTY') aliveCount++;
        if (cell.state === 'CANCER') cancerCount++;
      }
    }
  }
  
  // Draw the grid
  function draw() {
    if (!ctx) return;
    
    ctx.fillStyle = '#1a1a2e';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const cell = cells[y][x];
        const stateInfo = CellState[cell.state];
        
        // Cell background
        ctx.fillStyle = stateInfo.color;
        ctx.fillRect(x * cellSize + 1, y * cellSize + 1, cellSize - 2, cellSize - 2);
        
        // Cell symbol
        if (cell.state !== 'EMPTY') {
          ctx.fillStyle = cell.state === 'CANCER' ? '#fff' : '#fff';
          ctx.font = `${cellSize * 0.6}px monospace`;
          ctx.textAlign = 'center';
          ctx.textBaseline = 'middle';
          ctx.fillText(stateInfo.symbol, x * cellSize + cellSize/2, y * cellSize + cellSize/2);
        }
        
        // Observation indicator
        if (cell.observationAware && cell.state !== 'EMPTY') {
          ctx.strokeStyle = '#ff0000';
          ctx.lineWidth = 2;
          ctx.strokeRect(x * cellSize + 2, y * cellSize + 2, cellSize - 4, cellSize - 4);
        }
      }
    }
    
    // Grid lines
    ctx.strokeStyle = '#333';
    ctx.lineWidth = 1;
    for (let x = 0; x <= width; x++) {
      ctx.beginPath();
      ctx.moveTo(x * cellSize, 0);
      ctx.lineTo(x * cellSize, height * cellSize);
      ctx.stroke();
    }
    for (let y = 0; y <= height; y++) {
      ctx.beginPath();
      ctx.moveTo(0, y * cellSize);
      ctx.lineTo(width * cellSize, y * cellSize);
      ctx.stroke();
    }
  }
  
  // Animation loop
  let lastTime = 0;
  function animate(time) {
    if (running && time - lastTime > speed) {
      step();
      lastTime = time;
    }
    draw();
    requestAnimationFrame(animate);
  }
  
  // Handle canvas click
  function handleClick(e) {
    const rect = canvas.getBoundingClientRect();
    const x = Math.floor((e.clientX - rect.left) / cellSize);
    const y = Math.floor((e.clientY - rect.top) / cellSize);
    
    if (selectedTool === 'PHI_PATTERN') {
      // Place φ●◑∞ cross pattern
      setCell(x, y, 'LIFE_FORCE');
      setCell(x-1, y, 'LIFE_FORCE');
      setCell(x+1, y, 'LIFE_FORCE');
      setCell(x, y-1, 'LIFE_FORCE');
      setCell(x, y+1, 'LIFE_FORCE');
    } else {
      setCell(x, y, selectedTool);
    }
    updateStats();
  }
  
  // Handle drag
  let isDragging = false;
  function handleMouseDown(e) {
    isDragging = true;
    handleClick(e);
  }
  function handleMouseMove(e) {
    if (isDragging) handleClick(e);
  }
  function handleMouseUp() {
    isDragging = false;
  }
  
  // Randomize (adds to existing board)
  function randomize() {
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        if (Math.random() < 0.25) {
          const r = Math.random();
          if (r < 0.4) setCell(x, y, 'SUPERPOSITION');
          else if (r < 0.7) setCell(x, y, 'CREATIVE');
          else if (r < 0.9) setCell(x, y, 'ANALYTIC');
          else setCell(x, y, 'LIFE_FORCE');
        }
      }
    }
    updateStats();
  }
  
  // New random board (clear then randomize)
  function newBoard() {
    initGrid();
    randomize();
  }
  
  // Add cancer cluster
  function addCancerCluster() {
    const cx = Math.floor(Math.random() * (width - 4)) + 2;
    const cy = Math.floor(Math.random() * (height - 4)) + 2;
    for (let dy = -1; dy <= 1; dy++) {
      for (let dx = -1; dx <= 1; dx++) {
        if (Math.random() < 0.7) {
          setCell(cx + dx, cy + dy, 'CANCER');
        }
      }
    }
    updateStats();
  }
  
  // Clear
  function clear() {
    initGrid();
  }
  
  onMount(() => {
    ctx = canvas.getContext('2d');
    initGrid();
    requestAnimationFrame(animate);
  });
</script>

<div class="game-container">
  <div class="controls">
    <button class="btn primary" on:click={() => running = !running}>
      {running ? '⏸ Pause' : '▶ Play'}
    </button>
    <button class="btn" on:click={step} disabled={running}>Step</button>
    <button class="btn" on:click={newBoard}>🎲 New Board</button>
    <button class="btn" on:click={randomize}>➕ Add Random</button>
    <button class="btn danger" on:click={addCancerCluster}>☠️ Add Cancer</button>
    <button class="btn" on:click={clear}>🗑 Clear</button>
    
    <label class="toggle">
      <input type="checkbox" bind:checked={quantumMode}>
      <span>Quantum Mode</span>
    </label>
    
    <label class="speed">
      Speed: <input type="range" min="50" max="500" value={550 - speed} on:input={(e) => speed = 550 - e.target.value}>
    </label>
  </div>
  
  <div class="toolbar">
    <span>Tools:</span>
    {#each Object.entries(CellState) as [key, info]}
      <button 
        class="tool-btn" 
        class:active={selectedTool === key}
        style="background: {info.color}"
        on:click={() => selectedTool = key}
        title={info.name}
      >
        {info.symbol || '⬜'}
      </button>
    {/each}
    <button 
      class="tool-btn"
      class:active={selectedTool === 'PHI_PATTERN'}
      style="background: linear-gradient(45deg, #f472b6, #a855f7)"
      on:click={() => selectedTool = 'PHI_PATTERN'}
      title="φ●◑∞ Cross Pattern (Immune Response)"
    >
      ✚
    </button>
  </div>
  
  <div class="legend">
    <div class="legend-item"><span class="swatch" style="background: #a855f7"></span> Creative (●●●●)</div>
    <div class="legend-item"><span class="swatch" style="background: #3b82f6"></span> Analytic (⊥⊥⊥⊥)</div>
    <div class="legend-item"><span class="swatch" style="background: #22c55e"></span> Superposition (◑◑◑◑)</div>
    <div class="legend-item"><span class="swatch" style="background: #f472b6"></span> Life Force (φ●◑∞)</div>
    <div class="legend-item"><span class="swatch" style="background: #ef4444"></span> Cancer (ignores death!)</div>
  </div>
  
  <div class="canvas-wrapper">
    <canvas 
      bind:this={canvas}
      width={width * cellSize}
      height={height * cellSize}
      on:mousedown={handleMouseDown}
      on:mousemove={handleMouseMove}
      on:mouseup={handleMouseUp}
      on:mouseleave={handleMouseUp}
    />
  </div>
  
  <div class="stats">
    <span>Generation: <strong>{generation}</strong></span>
    <span>Alive: <strong style="color: #22c55e">{aliveCount}</strong></span>
    <span>Cancer: <strong style="color: #ef4444">{cancerCount}</strong></span>
  </div>
  
  {#if showInfo}
  <div class="info-panel">
    <button class="close-btn" on:click={() => showInfo = false}>×</button>
    <h3>🔬 The Cancer Model</h3>
    <p><strong>Normal cells</strong> follow Heisenberg rules - awareness of observation triggers collapse (apoptosis!)</p>
    <p><strong style="color: #ef4444">Cancer cells</strong> have a BROKEN Heisenberg response - they refuse to collapse, ignore death signals, and spread!</p>
    <p><strong style="color: #f472b6">φ●◑∞ Life Force</strong> acts as immune response - surround cancer with 5+ life force cells to destroy it!</p>
    <h4>Controls</h4>
    <ul>
      <li>Click/drag to place cells</li>
      <li>Use toolbar to select cell type</li>
      <li>"Add Cancer" introduces a tumor cluster</li>
      <li>Watch the immune response fight back!</li>
    </ul>
  </div>
  {/if}
</div>

<style>
  .game-container {
    display: flex;
    flex-direction: column;
    gap: 1rem;
    align-items: center;
  }
  
  .controls {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
  }
  
  .btn {
    padding: 0.5rem 1rem;
    border: none;
    border-radius: 0.5rem;
    background: #333;
    color: white;
    cursor: pointer;
    font-size: 1rem;
    transition: all 0.2s;
  }
  
  .btn:hover {
    background: #444;
    transform: translateY(-1px);
  }
  
  .btn:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }
  
  .btn.primary {
    background: linear-gradient(135deg, #a855f7, #ec4899);
  }
  
  .btn.primary:hover {
    background: linear-gradient(135deg, #9333ea, #db2777);
  }
  
  .btn.danger {
    background: #dc2626;
  }
  
  .btn.danger:hover {
    background: #ef4444;
  }
  
  .toggle {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem;
    background: #333;
    border-radius: 0.5rem;
  }
  
  .speed {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem;
    background: #333;
    border-radius: 0.5rem;
  }
  
  .toolbar {
    display: flex;
    gap: 0.5rem;
    align-items: center;
    padding: 0.5rem;
    background: #222;
    border-radius: 0.5rem;
  }
  
  .tool-btn {
    width: 2.5rem;
    height: 2.5rem;
    border: 2px solid transparent;
    border-radius: 0.5rem;
    cursor: pointer;
    font-size: 1.2rem;
    transition: all 0.2s;
  }
  
  .tool-btn.active {
    border-color: white;
    transform: scale(1.1);
  }
  
  .canvas-wrapper {
    border: 2px solid #333;
    border-radius: 0.5rem;
    overflow: hidden;
  }
  
  canvas {
    display: block;
    cursor: crosshair;
  }
  
  .stats {
    display: flex;
    gap: 2rem;
    font-size: 1.1rem;
  }
  
  .info-panel {
    position: relative;
    background: rgba(0, 0, 0, 0.7);
    border: 1px solid #444;
    border-radius: 0.5rem;
    padding: 1rem;
    max-width: 500px;
  }
  
  .info-panel h3 {
    margin-bottom: 0.5rem;
    color: #f472b6;
  }
  
  .info-panel h4 {
    margin-top: 1rem;
    margin-bottom: 0.5rem;
    color: #a855f7;
  }
  
  .info-panel p {
    margin-bottom: 0.5rem;
    font-size: 0.9rem;
    line-height: 1.5;
  }
  
  .info-panel ul {
    font-size: 0.9rem;
    padding-left: 1.5rem;
  }
  
  .close-btn {
    position: absolute;
    top: 0.5rem;
    right: 0.5rem;
    background: none;
    border: none;
    color: #888;
    font-size: 1.5rem;
    cursor: pointer;
  }
  
  .legend {
    display: flex;
    gap: 1rem;
    flex-wrap: wrap;
    justify-content: center;
    font-size: 0.85rem;
    color: #888;
  }
  
  .legend-item {
    display: flex;
    align-items: center;
    gap: 0.3rem;
  }
  
  .swatch {
    width: 1rem;
    height: 1rem;
    border-radius: 0.25rem;
  }
</style>
