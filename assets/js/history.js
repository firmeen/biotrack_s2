(function initHistory() {
  const input = document.getElementById('history-date');
  const btn = document.getElementById('history-load');
  const tbody = document.querySelector('#history-table tbody');
  const state = document.getElementById('history-state');

  btn.addEventListener('click', async () => {
    if (!input.value) return stateMessage(state, 'Please select a date.', 'badge warning');
    stateMessage(state, 'Loading history…');
    tbody.innerHTML = '';
    try {
      const rows = await api.history(input.value);
      if (!rows.length) return stateMessage(state, 'No readings found for this date.');
      rows.forEach((r) => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td>${formatTimestamp(r.timestamp)}</td><td>${r.BPM_avg ?? '--'}</td><td>${r.TempC ?? '--'}</td><td>${r.IR ?? '--'}</td>`;
        tbody.appendChild(tr);
      });
      stateMessage(state, `Loaded ${rows.length} readings.`, 'badge success');
    } catch (err) {
      stateMessage(state, `Error: ${err.message}`, 'badge danger');
    }
  });
})();
