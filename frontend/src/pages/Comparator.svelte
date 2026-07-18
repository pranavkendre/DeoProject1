<script>
  import { states, comparatorResults, comparatorLoading, comparatorError, activePage, dbBenchmarks } from '../store.js';

  const API = 'http://127.0.0.1:8000';

  // Each scenario slot
  let scenarios = [
    { label: 'Scenario A', state: '', sector: '', user_capital: 500000, user_risk_tolerance: 'Medium', location_tier: 'Tier-2', operational_scale: 'Small', distribution_mode: 'Local Retail' },
    { label: 'Scenario B', state: '', sector: '', user_capital: 500000, user_risk_tolerance: 'Medium', location_tier: 'Tier-2', operational_scale: 'Small', distribution_mode: 'Local Retail' },
  ];
  let threeMode = false;

  function getSectors(stateName) {
    const s = $states.find(s => s.name === stateName);
    return s ? s.sectors : [];
  }

  function getMetaForSector(stateName, sectorName) {
    return $dbBenchmarks.find(b => b.state === stateName && b.sector === sectorName) || null;
  }

  function addScenario() {
    if (scenarios.length < 3) {
      scenarios = [...scenarios, { label: 'Scenario C', state: '', sector: '', user_capital: 500000, user_risk_tolerance: 'Medium', location_tier: 'Tier-2', operational_scale: 'Small', distribution_mode: 'Local Retail' }];
      threeMode = true;
    }
  }

  function removeScenario() {
    if (scenarios.length > 2) {
      scenarios = scenarios.slice(0, 2);
      threeMode = false;
    }
  }

  function formatCurrency(val) {
    return new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(val);
  }

  function formatShortCap(val) {
    if (val >= 10000000) return (val / 10000000).toFixed(1) + ' Cr';
    if (val >= 100000)   return (val / 100000).toFixed(1) + ' L';
    return (val / 1000).toFixed(0) + 'k';
  }

  function verdictColor(v) {
    if (v === 'Strong Fit')      return '#10b981';
    if (v === 'Conditional Fit') return '#f97316';
    return '#ef4444';
  }

  function trendIcon(t) {
    return t === 'Rising' ? '↑' : t === 'Declining' ? '↓' : '→';
  }
  function trendColor(t) {
    return t === 'Rising' ? '#10b981' : t === 'Declining' ? '#ef4444' : '#6b7280';
  }

  async function handleCompare() {
    for (const s of scenarios) {
      if (!s.state || !s.sector) {
        comparatorError.set('Please select a state and sector for every scenario.');
        return;
      }
    }
    comparatorLoading.set(true);
    comparatorError.set(null);
    comparatorResults.set(null);
    try {
      const res = await fetch(`${API}/compare`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ scenarios })
      });
      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.detail || 'Server error');
      }
      comparatorResults.set(await res.json());
    } catch (e) {
      comparatorError.set(e.message || 'Failed to reach backend.');
    } finally {
      comparatorLoading.set(false);
    }
  }
</script>

<!-- ── NAV ─────────────────────────────────────────────────────────────────── -->
<header class="comp-header">
  <div class="logo-area">
    <div class="logo-box"><div class="logo-inner"></div></div>
    <h1>StepOne <span>Comparator</span></h1>
  </div>
  <button class="back-btn" on:click={() => activePage.set('form')}>← Back to Analyser</button>
</header>

<p class="page-sub">Set up 2-3 business scenarios side by side and see which one wins.</p>

<!-- ── SCENARIO BUILDER ───────────────────────────────────────────────────── -->
<div class="scenario-builder glass-panel">
  <div class="builder-top">
    <h2 class="section-title">Configure Scenarios</h2>
    <div class="slot-controls">
      {#if scenarios.length < 3}
        <button class="pill-btn add" on:click={addScenario}>+ Add Scenario C</button>
      {:else}
        <button class="pill-btn remove" on:click={removeScenario}>− Remove Scenario C</button>
      {/if}
    </div>
  </div>

  <div class="scenarios-grid" class:three={threeMode}>
    {#each scenarios as sc, i}
      {@const sectors = getSectors(sc.state)}
      {@const meta = getMetaForSector(sc.state, sc.sector)}
      <div class="scenario-card">
        <div class="sc-label-row">
          <span class="sc-badge">{sc.label}</span>
          {#if meta}
            <span class="trend-badge" style="color:{trendColor(meta.sector_trend)}">
              {trendIcon(meta.sector_trend)} {meta.sector_trend}
            </span>
          {/if}
        </div>

        <div class="sc-field">
          <label>State</label>
          <select bind:value={sc.state} on:change={() => sc.sector = ''}>
            <option value="">Select State</option>
            {#each $states as s}<option value={s.name}>{s.name}</option>{/each}
          </select>
        </div>

        <div class="sc-field">
          <label>Sector</label>
          <select bind:value={sc.sector} disabled={!sc.state}>
            <option value="">Select Sector</option>
            {#each sectors as s}<option value={s.sector}>{s.sector}</option>{/each}
          </select>
        </div>

        <div class="sc-field">
          <label>Capital: <strong>{formatShortCap(sc.user_capital)}</strong></label>
          <input type="range" min="50000" max="3000000" step="25000" bind:value={sc.user_capital} />
          <div class="range-labels"><span>₹50k</span><span>₹30L+</span></div>
        </div>

        <div class="sc-inline-fields">
          <div class="sc-field half">
            <label>Scale</label>
            <select bind:value={sc.operational_scale}>
              <option>Micro</option><option>Small</option><option>Medium</option>
            </select>
          </div>
          <div class="sc-field half">
            <label>Location</label>
            <select bind:value={sc.location_tier}>
              <option>Tier-1</option><option>Tier-2</option><option>Tier-3</option>
            </select>
          </div>
        </div>

        <div class="sc-field">
          <label>Distribution</label>
          <select bind:value={sc.distribution_mode}>
            <option>Local Retail</option>
            <option>B2B Wholesale</option>
            <option>D2C E-commerce</option>
          </select>
        </div>

        <div class="sc-field">
          <label>Risk Profile</label>
          <div class="risk-pills">
            {#each ['Low','Medium','High'] as r}
              <button type="button" class="risk-pill {sc.user_risk_tolerance === r ? 'active-'+r.toLowerCase() : ''}"
                on:click={() => sc.user_risk_tolerance = r}>{r}</button>
            {/each}
          </div>
        </div>
      </div>
    {/each}
  </div>

  {#if $comparatorError}
    <div class="error-box">{$comparatorError}</div>
  {/if}

  <button class="compare-btn" on:click={handleCompare} disabled={$comparatorLoading}>
    {#if $comparatorLoading}
      <span class="spinner"></span> Running Simulations…
    {:else}
      Compare Scenarios
    {/if}
  </button>
</div>

<!-- ── RESULTS TABLE ──────────────────────────────────────────────────────── -->
{#if $comparatorResults}
  {@const res = $comparatorResults.scenarios}
  {@const winner = res.reduce((a, b) => a.feasibility_score > b.feasibility_score ? a : b)}

  <div class="results-section glass-panel">
    <div class="results-header">
      <h2 class="section-title">Comparison Results</h2>
      <div class="winner-badge">
        🏆 Best Fit: <strong>{winner.label}</strong> — {winner.state} / {winner.sector}
      </div>
    </div>

    <!-- Score cards -->
    <div class="score-cards" class:three={res.length === 3}>
      {#each res as r}
        <div class="score-card {r.label === winner.label ? 'winner' : ''}">
          <div class="sc-meta">
            <span class="sc-name">{r.label}</span>
            <span class="sc-location">{r.state}</span>
          </div>
          <div class="sector-name">{r.sector}</div>
          <div class="big-score" style="color:{verdictColor(r.verdict)}">{r.feasibility_score}</div>
          <div class="verdict-tag" style="background:{verdictColor(r.verdict)}20; color:{verdictColor(r.verdict)}; border:1px solid {verdictColor(r.verdict)}50">
            {r.verdict}
          </div>
          <div class="density-trend">
            <span class="dt-badge">{r.sector_meta.competition_density}</span>
            <span class="dt-badge trend" style="color:{trendColor(r.sector_meta.sector_trend)}">
              {trendIcon(r.sector_meta.sector_trend)} {r.sector_meta.sector_trend}
            </span>
          </div>
          {#if r.top_cities.length > 0}
            <div class="best-city">📍 Best city: <strong>{r.top_cities[0].city}</strong></div>
          {/if}
          {#if r.label === winner.label}
            <div class="winner-crown">Recommended</div>
          {/if}
        </div>
      {/each}
    </div>

    <!-- Metrics comparison table -->
    <h3 class="comp-table-title">Detailed Metrics</h3>
    <div class="comp-table-wrapper">
      <table class="comp-table">
        <thead>
          <tr>
            <th>Metric</th>
            {#each res as r}<th>{r.label}</th>{/each}
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Feasibility Score</td>
            {#each res as r}
              <td class="metric-val" style="color:{verdictColor(r.verdict)}">{r.feasibility_score} / 100</td>
            {/each}
          </tr>
          <tr>
            <td>Capital Score (40)</td>
            {#each res as r}<td class="metric-val">{r.breakdown.capital_score_earned}</td>{/each}
          </tr>
          <tr>
            <td>Demand Score (30)</td>
            {#each res as r}<td class="metric-val">{r.breakdown.demand_score_earned}</td>{/each}
          </tr>
          <tr>
            <td>Risk Score (30)</td>
            {#each res as r}<td class="metric-val">{r.breakdown.risk_score_earned}</td>{/each}
          </tr>
          <tr>
            <td>Min Capital Needed</td>
            {#each res as r}<td class="metric-val">{formatCurrency(r.financial_blueprint.adjusted_min_capital)}</td>{/each}
          </tr>
          <tr>
            <td>Breakeven (months)</td>
            {#each res as r}<td class="metric-val">{r.financial_blueprint.estimated_breakeven_months} mo</td>{/each}
          </tr>
          <tr>
            <td>Margin Range</td>
            {#each res as r}<td class="metric-val">{r.financial_blueprint.expected_margin_range}</td>{/each}
          </tr>
          <tr>
            <td>Capital Status</td>
            {#each res as r}
              <td class="metric-val" style="color:{r.capital_adequacy.status==='Surplus'?'#10b981':'#ef4444'}">
                {r.capital_adequacy.status}
              </td>
            {/each}
          </tr>
          <tr>
            <td>Competition</td>
            {#each res as r}<td class="metric-val">{r.sector_meta.competition_density}</td>{/each}
          </tr>
          <tr>
            <td>Sector Trend</td>
            {#each res as r}
              <td class="metric-val" style="color:{trendColor(r.sector_meta.sector_trend)}">
                {trendIcon(r.sector_meta.sector_trend)} {r.sector_meta.sector_trend}
              </td>
            {/each}
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Warnings per scenario -->
    {#if res.some(r => r.strategic_fit_warnings?.length > 0)}
      <div class="warnings-section">
        <h3 class="comp-table-title">Strategic Warnings</h3>
        <div class="warn-grid" class:three={res.length === 3}>
          {#each res as r}
            <div class="warn-col">
              <div class="warn-col-title">{r.label}</div>
              {#if r.strategic_fit_warnings?.length > 0}
                {#each r.strategic_fit_warnings as w}
                  <div class="warn-item">⚠ {w}</div>
                {/each}
              {:else}
                <div class="warn-clear">✓ No warnings</div>
              {/if}
            </div>
          {/each}
        </div>
      </div>
    {/if}

    <button class="reset-btn" on:click={() => { comparatorResults.set(null); }}>
      Reset & Compare Again
    </button>
  </div>
{/if}

<style>
  .comp-header {
    display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 0.5rem;
  }
  .logo-area { display: flex; align-items: center; gap: 0.75rem; }
  .logo-box {
    width: 30px; height: 30px;
    background: linear-gradient(135deg, var(--accent), var(--accent-hover));
    border-radius: 8px; display: flex; align-items: center; justify-content: center;
  }
  .logo-inner { width: 12px; height: 12px; border: 2px solid white; border-radius: 3px; background: rgba(255,255,255,0.2); }
  h1 { font-size: 2rem; color: var(--text-primary); letter-spacing: -1px; }
  h1 span { background: linear-gradient(135deg,#eab308,var(--accent)); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
  .back-btn {
    background: #fff; border: 1px solid var(--border-color); border-radius: 20px;
    padding: 0.5rem 1.25rem; color: var(--text-secondary); font-size: 0.85rem; font-weight: 600;
  }
  .back-btn:hover { background:#f8fafc; color:var(--text-primary); transform:translateX(-2px); }
  .page-sub { color: var(--text-secondary); font-size: 0.95rem; margin-bottom: 2rem; }

  /* Builder */
  .scenario-builder { text-align: left; margin-bottom: 2rem; }
  .builder-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem; }
  .section-title { font-size: 1.5rem; color: var(--text-primary); letter-spacing: -0.3px; }
  .slot-controls { display: flex; gap: 0.5rem; }
  .pill-btn { border-radius: 20px; padding: 0.4rem 1rem; font-size: 0.82rem; font-weight: 700; border: none; cursor: pointer; }
  .pill-btn.add { background: var(--accent); color: #fff; }
  .pill-btn.remove { background: #fee2e2; color: #991b1b; }

  .scenarios-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; margin-bottom: 1.5rem; }
  .scenarios-grid.three { grid-template-columns: 1fr 1fr 1fr; }
  @media(max-width:768px) { .scenarios-grid, .scenarios-grid.three { grid-template-columns: 1fr; } }

  .scenario-card {
    background: #f8fafc; border: 1px solid var(--border-color); border-radius: 16px;
    padding: 1.5rem; display: flex; flex-direction: column; gap: 0.9rem;
  }
  .sc-label-row { display: flex; justify-content: space-between; align-items: center; }
  .sc-badge { font-weight: 700; font-size: 0.9rem; color: var(--accent-hover); background: #fff7ed; border: 1px solid #ffedd5; padding: 0.2rem 0.7rem; border-radius: 20px; }
  .trend-badge { font-size: 0.78rem; font-weight: 700; }
  .sc-field { display: flex; flex-direction: column; gap: 0.3rem; }
  .sc-field label { font-size: 0.82rem; font-weight: 600; color: var(--text-secondary); }
  .sc-field select, .sc-field input[type=range] { width: 100%; }
  select {
    padding: 0.65rem 1rem; background: #fff; border: 1px solid var(--border-color);
    border-radius: 10px; font-size: 0.9rem; color: var(--text-primary); -webkit-appearance: none;
  }
  select:focus { outline: none; border-color: var(--accent); }
  input[type=range] { -webkit-appearance:none; height:6px; background:#e2e8f0; border-radius:4px; outline:none; margin:0; }
  input[type=range]::-webkit-slider-thumb { -webkit-appearance:none; width:18px; height:18px; border-radius:50%; background:var(--accent); border:2px solid #fff; cursor:pointer; box-shadow:0 1px 4px rgba(0,0,0,.15); }
  .range-labels { display:flex; justify-content:space-between; font-size:0.72rem; color:var(--text-muted); }
  .sc-inline-fields { display:grid; grid-template-columns:1fr 1fr; gap:0.75rem; }
  .sc-field.half {}
  .risk-pills { display:flex; gap:0.5rem; }
  .risk-pill { flex:1; padding:0.4rem 0; border-radius:8px; font-size:0.82rem; font-weight:600; background:#f1f5f9; border:1px solid var(--border-color); color:var(--text-secondary); cursor:pointer; transition:all .15s; }
  .risk-pill.active-low { background:#ecfdf5; border-color:#10b981; color:#065f46; }
  .risk-pill.active-medium { background:#fff7ed; border-color:var(--accent); color:#ea580c; }
  .risk-pill.active-high { background:#fef2f2; border-color:#ef4444; color:#991b1b; }

  .error-box { background:#fef2f2; border:1px solid #fee2e2; border-radius:10px; padding:0.85rem 1.25rem; color:#991b1b; font-size:0.9rem; margin-bottom:1rem; }
  .compare-btn {
    background: linear-gradient(135deg, var(--accent), var(--accent-hover));
    color: #fff; border: none; border-radius: 12px; padding: 1.1rem 2rem;
    font-size: 1rem; font-weight: 700; width: 100%; cursor: pointer;
    box-shadow: rgba(249,115,22,0.2) 0 6px 20px; display: flex; align-items: center; justify-content: center; gap: 0.5rem;
  }
  .compare-btn:hover { transform:translateY(-1px); box-shadow:rgba(249,115,22,0.3) 0 10px 28px; }
  .compare-btn:disabled { opacity:.65; cursor:not-allowed; transform:none; }
  .spinner { display:inline-block; width:18px; height:18px; border:3px solid rgba(255,255,255,.3); border-top-color:#fff; border-radius:50%; animation:spin .8s linear infinite; }

  /* Results */
  .results-section { text-align:left; }
  .results-header { display:flex; justify-content:space-between; align-items:center; margin-bottom:1.75rem; flex-wrap:wrap; gap:1rem; }
  .winner-badge { background:#ecfdf5; border:1px solid #a7f3d0; color:#065f46; border-radius:10px; padding:0.5rem 1rem; font-size:0.88rem; }

  .score-cards { display:grid; grid-template-columns:1fr 1fr; gap:1.25rem; margin-bottom:2rem; }
  .score-cards.three { grid-template-columns:1fr 1fr 1fr; }
  @media(max-width:768px) { .score-cards, .score-cards.three { grid-template-columns:1fr; } }

  .score-card {
    background:#fff; border:1px solid var(--border-color); border-radius:16px;
    padding:1.5rem; display:flex; flex-direction:column; gap:0.6rem; position:relative;
    text-align:center;
  }
  .score-card.winner { border-color:var(--accent); box-shadow:rgba(249,115,22,.12) 0 6px 20px; }
  .sc-meta { display:flex; justify-content:space-between; }
  .sc-name { font-weight:700; font-size:0.9rem; color:var(--accent-hover); }
  .sc-location { font-size:0.78rem; color:var(--text-muted); }
  .sector-name { font-size:0.88rem; font-weight:600; color:var(--text-secondary); }
  .big-score { font-size:3rem; font-weight:800; letter-spacing:-2px; line-height:1; }
  .verdict-tag { border-radius:20px; padding:0.25rem 0.75rem; font-size:0.82rem; font-weight:700; display:inline-block; align-self:center; }
  .density-trend { display:flex; gap:0.5rem; justify-content:center; flex-wrap:wrap; }
  .dt-badge { font-size:0.75rem; font-weight:600; background:#f1f5f9; border:1px solid var(--border-color); border-radius:6px; padding:0.2rem 0.55rem; color:var(--text-secondary); }
  .dt-badge.trend { background:transparent; border:none; }
  .best-city { font-size:0.78rem; color:var(--text-muted); }
  .winner-crown { font-size:0.75rem; font-weight:700; color:#fff; background:var(--accent); border-radius:6px; padding:0.2rem 0.6rem; align-self:center; }

  .comp-table-title { font-size:1.1rem; color:var(--text-primary); margin:1.75rem 0 1rem; font-weight:700; }
  .comp-table-wrapper { overflow-x:auto; }
  .comp-table { width:100%; border-collapse:collapse; font-size:0.88rem; }
  .comp-table th { background:#f8fafc; padding:0.75rem 1rem; text-align:left; font-weight:700; color:var(--text-secondary); border-bottom:2px solid var(--border-color); font-size:0.82rem; text-transform:uppercase; letter-spacing:0.3px; }
  .comp-table td { padding:0.7rem 1rem; border-bottom:1px solid var(--border-color); color:var(--text-secondary); }
  .comp-table tr:last-child td { border-bottom:none; }
  .comp-table tr:hover td { background:#fafafa; }
  .metric-val { font-weight:600; color:var(--text-primary); font-size:0.9rem; }

  .warnings-section { margin-top:1.5rem; }
  .warn-grid { display:grid; grid-template-columns:1fr 1fr; gap:1rem; }
  .warn-grid.three { grid-template-columns:1fr 1fr 1fr; }
  @media(max-width:768px) { .warn-grid, .warn-grid.three { grid-template-columns:1fr; } }
  .warn-col { background:#fffbeb; border:1px solid #fde68a; border-radius:12px; padding:1rem; }
  .warn-col-title { font-weight:700; font-size:0.85rem; color:#92400e; margin-bottom:0.5rem; }
  .warn-item { font-size:0.82rem; color:#78350f; line-height:1.4; margin-bottom:0.4rem; padding-left:0.25rem; }
  .warn-clear { font-size:0.85rem; color:#065f46; font-weight:600; }

  .reset-btn { margin-top:2rem; background:#fff; border:1px solid var(--accent); border-radius:10px; padding:0.85rem 2rem; color:var(--accent-hover); font-size:0.95rem; font-weight:600; cursor:pointer; }
  .reset-btn:hover { background:#fff7ed; }
</style>
