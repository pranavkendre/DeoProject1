<script>
  import { states, result, loading, error, selectedState, selectedSector, userCapital, userRisk, locationTier, operationalScale, distributionMode, activePage, dbBenchmarks } from '../store.js';

  // Derived sectors based on selected state
  $: stateObj = $states.find(s => s.name === $selectedState);
  $: availableSectors = stateObj?.sectors || [];
  $: selectedSectorMeta = $dbBenchmarks.find(b => b.state === $selectedState && b.sector === $selectedSector) || null;

  function handleStateChange() {
    $selectedSector = '';
  }

  function trendIcon(t) {
    return t === 'Rising' ? '↑' : t === 'Declining' ? '↓' : '→';
  }
  function trendColor(t) {
    return t === 'Rising' ? '#10b981' : t === 'Declining' ? '#ef4444' : '#6b7280';
  }

  /** @param {number} val */
  function formatCurrency(val) {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(val);
  }

  /** @param {number} val */
  function formatShortCap(val) {
    if (val >= 10000000) return (val / 10000000).toFixed(1) + ' Cr';
    if (val >= 100000) return (val / 100000).toFixed(1) + ' Lakh';
    return (val / 1000).toFixed(0) + 'k';
  }

  /** @param {Event} event */
  async function handleSubmit(event) {
    event.preventDefault();
    if (!$selectedState || !$selectedSector) {
      error.set('Please select both a state and a sector.');
      return;
    }
    loading.set(true);
    error.set(null);
    result.set(null);
    try {
      const response = await fetch('http://127.0.0.1:8000/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          state: $selectedState,
          sector: $selectedSector,
          user_capital: Number($userCapital),
          user_risk_tolerance: $userRisk,
          location_tier: $locationTier,
          operational_scale: $operationalScale,
          distribution_mode: $distributionMode
        })
      });
      if (!response.ok) {
        const errData = await response.json();
        throw new Error(errData.detail || 'Server error occurred');
      }
      const data = await response.json();
      result.set(data);
      activePage.set('dashboard');
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to connect to the backend server.';
      error.set(errorMessage || 'Failed to connect to the backend server.');
    } finally {
      loading.set(false);
    }
  }
</script>

<header class="app-header">
  <div class="logo-area">
    <div class="logo-icon-container"><div class="logo-icon-inner"></div></div>
    <h1>StepOne <span>Dashboard</span></h1>
  </div>
  <button class="comparator-nav-btn" on:click={() => activePage.set('comparator')}>
    ⚖ Compare Scenarios
  </button>
  <p class="subtitle">Next-Gen Regional Business Feasibility Engine</p>
</header>

<main class="main-content">
  <form on:submit|preventDefault={handleSubmit} class="glass-panel form-container" id="analysis-form">
    <div class="form-header">
      <h2 class="section-title">Configure Analysis Wizard</h2>
      <div class="status-indicator"><span class="status-dot"></span>Engine Online</div>
    </div>
    <p class="section-desc">Test your capital, region, and risk structures against historical and operational market benchmarks.</p>

    <div class="form-grid">
      <!-- Region Select -->
      <div class="form-group select-wrapper">
        <label for="state-select">Target Region (State)</label>
        <div class="select-container">
          <select id="state-select" bind:value={$selectedState} on:change={handleStateChange} required>
            <option value="" disabled selected>Select Region</option>
            {#each $states as s}
              <option value={s.name}>{s.name}</option>
            {/each}
          </select>
        </div>
      </div>

      <!-- Sector Select -->
      <div class="form-group select-wrapper">
        <label for="sector-select">Business Sector</label>
        <div class="select-container">
          <select id="sector-select" bind:value={$selectedSector} disabled={!$selectedState} required>
            <option value="" disabled selected>Select Business Category</option>
            {#each availableSectors as s}
              <option value={s.sector}>{s.sector}</option>
            {/each}
          </select>
        </div>
        {#if selectedSectorMeta}
          <div class="sector-badges">
            <span class="density-badge">{selectedSectorMeta.competition_density}</span>
            <span class="trend-badge-inline" style="color:{trendColor(selectedSectorMeta.sector_trend)}">
              {trendIcon(selectedSectorMeta.sector_trend)} {selectedSectorMeta.sector_trend} Sector
            </span>
          </div>
        {/if}
      </div>

      <!-- Left Column Stacking -->
      <div class="form-left-column">
        <!-- Capital Slider -->
        <div class="form-group slider-group">
          <div class="slider-header">
            <label for="capital-slider">Initial Capital Investment</label>
            <div class="capital-tier-badge" style="background: {$userCapital < 250000 ? '#eab30815' : $userCapital < 700000 ? '#f9731625' : $userCapital < 1500000 ? '#ea580c15' : '#c2410c15'}; color: {$userCapital < 250000 ? '#eab308' : $userCapital < 700000 ? '#f97316' : $userCapital < 1500000 ? '#ea580c' : '#c2410c'}; border: 1px solid {$userCapital < 250000 ? '#eab30830' : $userCapital < 700000 ? '#f9731630' : $userCapital < 1500000 ? '#ea580c30' : '#c2410c30'};">
              {$userCapital < 250000 ? 'Micro Budget' : $userCapital < 700000 ? 'Lean Growth Startup' : $userCapital < 1500000 ? 'Commercial Scale' : 'Enterprise/Industrial Scale'}
            </div>
            <span class="capital-display" id="capital-val" style="color: {$userCapital < 250000 ? '#eab308' : $userCapital < 700000 ? '#f97316' : $userCapital < 1500000 ? '#ea580c' : '#c2410c'}">{formatCurrency($userCapital)}</span>
          </div>
          <input id="capital-slider" type="range" min="50000" max="3000000" step="25000" bind:value={$userCapital} />
          <div class="slider-labels"><span>₹50,000</span><span>₹15,00,000</span><span>₹30,00,000+</span></div>
        </div>

        <!-- Diagnostic Framework Info Box -->
        <div class="framework-card">
          <div class="framework-title">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22c5.523 0 10-4.477 10-10S17.523 2 12 2 2 6.477 2 12s4.477 10 10 10z"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
            Analysis Checklist
          </div>
          <p class="framework-desc">Your inputs are evaluated against our regional database on three key alignment dimensions:</p>
          <div class="framework-list">
            <div class="framework-item">
              <span class="framework-dot"></span>
              <div class="framework-item-content">
                <span class="framework-item-title">Capital Adequacy (40%)</span>
                <span class="framework-item-desc">Checks if ₹{formatShortCap($userCapital)} covers baseline machinery, licensing, and opening inventory.</span>
              </div>
            </div>
            <div class="framework-item">
              <span class="framework-dot"></span>
              <div class="framework-item-content">
                <span class="framework-item-title">Regional Market Demand (30%)</span>
                <span class="framework-item-desc">Verifies consumption density and sector expansion growth metrics in {$selectedState || 'the target state'}.</span>
              </div>
            </div>
            <div class="framework-item">
              <span class="framework-dot"></span>
              <div class="framework-item-content">
                <span class="framework-item-title">Operator Risk Margin (30%)</span>
                <span class="framework-item-desc">Applies dynamic safety threshold buffers adjusted for low, medium, or high risk limits.</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Card-based Selectors -->
      <div class="selectors-grid">
        <!-- Scale Selector -->
        <div class="form-group">
          <span class="form-label" id="scale-label">Operational Scale</span>
          <div class="card-selector" aria-labelledby="scale-label">
            {#each ['Micro', 'Small', 'Medium'] as s}
              <button id="scale-{s.toLowerCase()}" type="button" class="selector-card {$operationalScale === s ? 'active' : ''}" on:click={() => $operationalScale = s}>
                {#if s === 'Micro'}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 22h20"/><path d="M12 22V12"/><path d="M12 12a5 5 0 0 1 5-5h3"/></svg>
                {:else if s === 'Small'}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
                {:else}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 20h20"/><path d="M5 17V8l4-3 4 3v9"/><path d="M13 17V9l4-3 4 3v8"/><path d="M9 17v-4"/></svg>
                {/if}
                <span class="card-title">{s} Scale</span>
                <span class="card-desc">{#if s === 'Micro'}Entry footprint{:else if s === 'Small'}Standard setup{:else}Large scale setup{/if}</span>
              </button>
            {/each}
          </div>
        </div>

        <!-- Location Tier -->
        <div class="form-group">
          <span class="form-label" id="tier-label">Location Tier</span>
          <div class="card-selector" aria-labelledby="tier-label">
            {#each ['Tier-1', 'Tier-2', 'Tier-3'] as t}
              <button id="tier-{t.toLowerCase()}" type="button" class="selector-card {$locationTier === t ? 'active' : ''}" on:click={() => $locationTier = t}>
                {#if t === 'Tier-1'}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="2" width="7" height="20" rx="1"/><rect x="14" y="8" width="7" height="14" rx="1"/><path d="M6 6h1M6 10h1M6 14h1M17 12h1M17 16h1"/></svg>
                {:else if t === 'Tier-2'}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/></svg>
                {:else}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22c5.523 0 10-4.477 10-10S17.523 2 12 2 2 6.477 2 12s4.477 10 10 10z"/><path d="M2 12h20"/><path d="M12 2v20"/></svg>
                {/if}
                <span class="card-title">{t}</span>
                <span class="card-desc">{#if t === 'Tier-1'}Urban center{:else if t === 'Tier-2'}Mid-sized city{:else}Rural district{/if}</span>
              </button>
            {/each}
          </div>
        </div>

        <!-- Distribution Mode -->
        <div class="form-group full-width">
          <span class="form-label" id="dist-label">Distribution Mode</span>
          <div class="card-selector tri-col" aria-labelledby="dist-label">
            {#each ['Local Retail', 'B2B Wholesale', 'D2C E-commerce'] as d}
              <button id="dist-{d.replace(/\s+/g, '-').toLowerCase()}" type="button" class="selector-card {$distributionMode === d ? 'active' : ''}" on:click={() => $distributionMode = d}>
                {#if d === 'Local Retail'}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3h18v18H3z"/><path d="M3 9h18"/><path d="M9 21V9"/><path d="M15 21V9"/></svg>
                {:else if d === 'B2B Wholesale'}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6"/><path d="M2 10v6"/><path d="M12 22V12"/><path d="M12 12L3 8.5"/><path d="M12 12l9-3.5"/><path d="M12 2l9 3.5-9 3.5L3 5.5 12 2z"/></svg>
                {:else}
                  <svg class="card-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>
                {/if}
                <span class="card-title">{d}</span>
                <span class="card-desc">{#if d === 'Local Retail'}Direct customer counter{:else if d === 'B2B Wholesale'}Bulk commerce channels{:else}D2C ecommerce & web sales{/if}</span>
              </button>
            {/each}
          </div>
        </div>

        <!-- Risk Tolerance -->
        <div class="form-group full-width">
          <span class="form-label" id="risk-label">Operator Risk Profile</span>
          <div class="pill-selector" aria-labelledby="risk-label">
            {#each ['Low', 'Medium', 'High'] as r}
              <button id="risk-{r.toLowerCase()}" type="button" class="pill-button {$userRisk === r ? 'active' : ''}" on:click={() => $userRisk = r}>
                <span class="dot-indicator {r.toLowerCase()}"></span>
                <span>{r} Risk Tolerance</span>
              </button>
            {/each}
          </div>
        </div>
      </div>
    </div>

    <!-- Action Button -->
    <div class="action-area">
      {#if $error}
        <div class="error-banner" id="error-message">
          <svg class="error-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
          <p>{$error}</p>
        </div>
      {/if}
      <button id="submit-btn" type="submit" class="submit-button" disabled={$loading}>
        {#if $loading}
          <span class="loader-spinner"></span> Simulating Scenarios...
        {:else}
          Evaluate Business Fit
        {/if}
      </button>
    </div>
  </form>
</main>

<style>
/* Header styling */
  .app-header {
    text-align: center;
    margin-bottom: 3.5rem;
    animation: fadeInUp 0.4s ease-out forwards;
    position: relative;
  }
  .comparator-nav-btn {
    position: absolute; right: 0; top: 0;
    background: #fff7ed; border: 1px solid #ffedd5; border-radius: 20px;
    padding: 0.5rem 1.1rem; color: var(--accent-hover); font-size: 0.85rem;
    font-weight: 700; cursor: pointer;
  }
  .comparator-nav-btn:hover { background: var(--accent); color: #fff; border-color: var(--accent); }
  .sector-badges { display: flex; gap: 0.5rem; margin-top: 0.35rem; flex-wrap: wrap; }
  .density-badge { font-size: 0.72rem; font-weight: 700; background: #f1f5f9; border: 1px solid var(--border-color); color: var(--text-secondary); padding: 0.15rem 0.55rem; border-radius: 6px; }
  .trend-badge-inline { font-size: 0.75rem; font-weight: 700; }
  .logo-area {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.85rem;
  }
  .logo-icon-container {
    width: 32px;
    height: 32px;
    background: linear-gradient(135deg, var(--accent) 0%, var(--accent-hover) 100%);
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .logo-icon-inner {
    width: 14px;
    height: 14px;
    border: 2px solid white;
    border-radius: 3px;
    background: rgba(255, 255, 255, 0.2);
  }
  h1 {
    font-size: 2.5rem;
    color: var(--text-primary);
    letter-spacing: -1px;
  }
  h1 span {
    background: linear-gradient(135deg, #eab308 0%, var(--accent) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
  .subtitle {
    color: var(--text-secondary);
    margin-top: 0.5rem;
    font-size: 1.05rem;
    font-weight: 500;
    letter-spacing: 0.2px;
  }

  /* Form Container */
  .form-container {
    width: 100%;
    box-sizing: border-box;
    text-align: left;
  }
  .form-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
  }
  .status-indicator {
    font-size: 0.75rem;
    font-weight: 600;
    background: #ecfdf5;
    color: #047857;
    border: 1px solid #a7f3d0;
    padding: 0.25rem 0.65rem;
    border-radius: 30px;
    display: flex;
    align-items: center;
    gap: 0.35rem;
  }
  .status-dot {
    width: 6px;
    height: 6px;
    background-color: #10b981;
    border-radius: 50%;
  }
  .section-title {
    font-size: 1.65rem;
    color: var(--text-primary);
    letter-spacing: -0.3px;
  }
  .section-desc {
    color: var(--text-secondary);
    font-size: 0.95rem;
    margin-bottom: 2.5rem;
    line-height: 1.5;
  }

  /* Input fields styling */
  .form-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.75rem;
    margin-bottom: 2rem;
  }
  @media (max-width: 600px) {
    .form-grid {
      grid-template-columns: 1fr;
      gap: 1.25rem;
    }
  }
  .form-group {
    display: flex;
    flex-direction: column;
    gap: 0.6rem;
  }
  .form-group label {
    font-family: var(--font-display);
    font-size: 0.92rem;
    font-weight: 600;
    color: var(--text-primary);
  }
  .select-container {
    position: relative;
    width: 100%;
  }
  .select-container::after {
    content: '';
    width: 0;
    height: 0;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 5px solid var(--text-secondary);
    position: absolute;
    right: 1.25rem;
    top: 50%;
    transform: translateY(-50%);
    pointer-events: none;
  }
  select {
    width: 100%;
    padding: 1rem 1.25rem;
    background-color: #f8fafc;
    border: 1px solid var(--border-color);
    border-radius: 12px;
    color: var(--text-primary);
    font-size: 0.98rem;
    cursor: pointer;
    transition: all 0.2s ease;
    -webkit-appearance: none;
    -moz-appearance: none;
    appearance: none;
  }
  select:focus {
    outline: none;
    border-color: var(--accent);
    box-shadow: 0 0 10px rgba(249, 115, 22, 0.15);
    background-color: #ffffff;
  }
  select:disabled {
    opacity: 0.45;
    cursor: not-allowed;
  }

  /* Capital Slider Group */
  .slider-group {
    margin-bottom: 0;
    background: #f8fafc;
    border: 1px solid var(--border-color);
    padding: 1.75rem;
    border-radius: 18px;
  }

  /* Left Column Stacking */
  .form-left-column {
    display: flex;
    flex-direction: column;
    gap: 1.75rem;
    height: 100%;
  }

  /* Framework Information Card */
  .framework-card {
    background: #ffffff;
    border: 1px solid var(--border-color);
    border-radius: 18px;
    padding: 2rem;
    box-shadow: rgba(0, 0, 0, 0.01) 0px 4px 6px -1px;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    text-align: left;
  }
  .framework-title {
    font-family: var(--font-display);
    font-size: 1.15rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }
  .framework-title svg {
    width: 20px;
    height: 20px;
    color: var(--accent);
  }
  .framework-desc {
    font-size: 0.88rem;
    color: var(--text-secondary);
    line-height: 1.5;
    margin-bottom: 1.25rem;
  }
  .framework-list {
    display: flex;
    flex-direction: column;
    gap: 0.85rem;
  }
  .framework-item {
    display: flex;
    gap: 0.75rem;
    align-items: flex-start;
  }
  .framework-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background-color: var(--accent);
    margin-top: 6px;
    flex-shrink: 0;
  }
  .framework-item-content {
    display: flex;
    flex-direction: column;
    gap: 0.15rem;
  }
  .framework-item-title {
    font-size: 0.88rem;
    font-weight: 600;
    color: var(--text-primary);
  }
  .framework-item-desc {
    font-size: 0.78rem;
    color: var(--text-muted);
    line-height: 1.4;
  }
  .slider-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.75rem;
    flex-wrap: wrap;
    gap: 0.5rem;
  }
  .capital-tier-badge {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    padding: 0.25rem 0.7rem;
    border-radius: 30px;
    letter-spacing: 0.5px;
    transition: all 0.3s ease;
  }
  .capital-display {
    font-family: var(--font-display);
    font-size: 1.65rem;
    font-weight: 800;
    transition: color 0.3s ease;
  }
  input[type="range"] {
    -webkit-appearance: none;
    width: 100%;
    height: 7px;
    background: #e2e8f0;
    border-radius: 4px;
    outline: none;
    margin: 0.75rem 0;
  }
  input[type="range"]::-webkit-slider-thumb {
    -webkit-appearance: none;
    width: 22px;
    height: 22px;
    border-radius: 50%;
    background: var(--accent);
    border: 3px solid #ffffff;
    cursor: pointer;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
    transition: transform 0.15s ease, background-color 0.15s ease;
  }
  input[type="range"]::-webkit-slider-thumb:hover {
    transform: scale(1.2);
    background: var(--accent-hover);
  }
  .slider-labels {
    display: flex;
    justify-content: space-between;
    font-size: 0.8rem;
    color: var(--text-secondary);
  }

  /* Card selectors styles */
  .selectors-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.75rem;
    margin-bottom: 2.5rem;
  }
  @media (max-width: 600px) {
    .selectors-grid {
      grid-template-columns: 1fr;
      gap: 1.5rem;
    }
  }
  .full-width {
    grid-column: span 2;
  }
  @media (max-width: 600px) {
    .full-width {
      grid-column: span 1;
    }
  }
  .card-selector {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.85rem;
  }
  .selector-card {
    background: #ffffff;
    border: 1px solid var(--border-color);
    border-radius: 14px;
    padding: 1.35rem 0.75rem;
    display: flex;
    flex-direction: column;
    gap: 0.55rem;
    align-items: center;
    color: var(--text-secondary);
    text-align: center;
    transition: all 0.2s ease;
    box-shadow: rgba(0, 0, 0, 0.01) 0px 4px 6px -1px;
  }
  .selector-card:hover {
    background: #f8fafc;
    border-color: var(--border-hover);
    transform: translateY(-1px);
  }
  .selector-card.active {
    background: #fff7ed; /* Very light orange tint */
    border-color: var(--accent);
    color: var(--text-primary);
    box-shadow: 
      0 0 0 1px var(--accent),
      rgba(249, 115, 22, 0.1) 0px 10px 15px -3px;
  }
  .card-icon {
    width: 24px;
    height: 24px;
    color: var(--text-muted);
    transition: color 0.25s ease;
  }
  .selector-card.active .card-icon {
    color: var(--accent);
  }
  .card-title {
    font-family: var(--font-display);
    font-weight: 600;
    font-size: 0.95rem;
  }
  .card-desc {
    font-size: 0.75rem;
    color: var(--text-muted);
    line-height: 1.35;
  }
  .selector-card.active .card-desc {
    color: var(--text-secondary);
  }

  /* Pill selector styles */
  .pill-selector {
    display: flex;
    background: #f1f5f9;
    border: 1px solid var(--border-color);
    border-radius: 30px;
    padding: 4px;
  }
  .pill-button {
    flex: 1;
    background: transparent;
    border: none;
    border-radius: 26px;
    padding: 0.85rem 0;
    font-size: 0.92rem;
    font-weight: 600;
    color: var(--text-secondary);
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 0.45rem;
  }
  .pill-button:hover {
    color: var(--text-primary);
    background: #e2e8f0;
  }
  .pill-button.active {
    background: var(--accent);
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(249, 115, 22, 0.25);
  }

  /* Status dot/indicators for Risk Profile */
  .dot-indicator {
    width: 8px;
    height: 8px;
    border-radius: 50%;
  }
  .dot-indicator.low {
    background-color: #10b981;
  }
  .dot-indicator.medium {
    background-color: #f97316;
  }
  .dot-indicator.high {
    background-color: #ef4444;
  }

  /* Submit / Error section */
  .action-area {
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
    margin-top: 2rem;
  }
  .error-banner {
    background: #fef2f2;
    border: 1px solid #fee2e2;
    border-radius: 12px;
    padding: 1rem 1.5rem;
    display: flex;
    gap: 0.85rem;
    align-items: center;
    color: #991b1b;
    text-align: left;
    font-size: 0.92rem;
  }
  .error-svg {
    width: 22px;
    height: 22px;
    flex-shrink: 0;
    color: #ef4444;
  }
  .submit-button {
    background: linear-gradient(135deg, var(--accent) 0%, var(--accent-hover) 100%);
    border: none;
    border-radius: 12px;
    padding: 1.3rem;
    font-size: 1.12rem;
    font-weight: 700;
    color: white;
    width: 100%;
    letter-spacing: 0.5px;
    box-shadow: rgba(249, 115, 22, 0.2) 0px 8px 24px;
  }
  .submit-button:hover {
    transform: translateY(-1px);
    box-shadow: rgba(249, 115, 22, 0.3) 0px 12px 30px;
  }
  .submit-button:active {
    transform: translateY(0);
  }
  .submit-button:disabled {
    opacity: 0.65;
    cursor: not-allowed;
    transform: none;
    box-shadow: none;
  }
  
  /* Spinner loader */
  .loader-spinner {
    display: inline-block;
    width: 20px;
    height: 20px;
    border: 3px solid rgba(255, 255, 255, 0.2);
    border-top-color: white;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
    margin-right: 10px;
    vertical-align: middle;
  }
</style>
