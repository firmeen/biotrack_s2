(async function initDashboard() {
  const lastUpdated = document.getElementById('last-updated');
  const modeBadge = document.getElementById('mode-badge');
  const latestBox = document.getElementById('latest-json');

  try {
    const [health, latest] = await Promise.all([api.health(), api.latest()]);
    modeBadge.textContent = (health.mode || 'unknown').toUpperCase();
    lastUpdated.textContent = `Last updated: ${formatTimestamp(latest.timestamp)}`;
    document.getElementById('kpi-bpm').textContent = `${latest.BPM_avg ?? '--'} bpm`;
    document.getElementById('kpi-temp').textContent = `${latest.TempC ?? '--'} °C`;
    document.getElementById('kpi-ir').textContent = `${latest.IR ?? '--'}`;
    document.getElementById('kpi-status').textContent = latest.overall_status || 'normal';
    latestBox.textContent = JSON.stringify(latest, null, 2);
  } catch (err) {
    lastUpdated.textContent = `Error: ${err.message}`;
    latestBox.textContent = 'Unable to load latest reading.';
  }
})();
