<script>
  import { onMount } from 'svelte';
  import { dbBenchmarks, activePage } from './store.js';
  import BusinessAnalysis from './pages/BusinessAnalysis.svelte';
  import Dashboard from './pages/Dashboard.svelte';
  import Comparator from './pages/Comparator.svelte';

  const API = 'http://127.0.0.1:8000';

  onMount(async () => {
    try {
      const res = await fetch(`${API}/benchmarks`);
      if (res.ok) {
        const data = await res.json();
        dbBenchmarks.set(data);
      }
    } catch (e) {
      console.error('Could not reach backend:', e);
    }
  });
</script>

{#if $activePage === 'form'}
  <BusinessAnalysis />
{:else if $activePage === 'dashboard'}
  <Dashboard />
{:else if $activePage === 'comparator'}
  <Comparator />
{/if}
