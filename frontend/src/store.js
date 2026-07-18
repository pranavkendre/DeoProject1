import { writable, derived } from 'svelte/store';

// ── Benchmark data from API ────────────────────────────────────────────────────
export const dbBenchmarks = writable([]);

// ── Derived state list ─────────────────────────────────────────────────────────
export const states = derived(dbBenchmarks, ($b) => {
  const map = {};
  for (const row of $b) {
    if (!map[row.state]) map[row.state] = [];
    map[row.state].push({ sector: row.sector, trend: row.sector_trend, density: row.competition_density });
  }
  return Object.entries(map).map(([name, sectors]) => ({ name, sectors }));
});

// ── Analysis form state ────────────────────────────────────────────────────────
export const selectedState   = writable('');
export const selectedSector  = writable('');
export const userCapital     = writable(500000);
export const userRisk        = writable('Medium');
export const locationTier    = writable('Tier-2');
export const operationalScale = writable('Small');
export const distributionMode = writable('Local Retail');

// ── Results ────────────────────────────────────────────────────────────────────
export const result  = writable(null);
export const error   = writable(null);
export const loading = writable(false);

// ── Active page: 'form' | 'dashboard' | 'comparator' ─────────────────────────
export const activePage = writable('form');

// ── Comparator state ───────────────────────────────────────────────────────────
export const comparatorResults  = writable(null);
export const comparatorLoading  = writable(false);
export const comparatorError    = writable(null);
