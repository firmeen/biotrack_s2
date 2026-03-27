(function initEvents() {
  const input = document.getElementById('events-date');
  const severity = document.getElementById('events-severity');
  const btn = document.getElementById('events-load');
  const list = document.getElementById('events-list');

  btn.addEventListener('click', async () => {
    if (!input.value) {
      list.innerHTML = '<div class="muted">Please select a date.</div>';
      return;
    }
    list.innerHTML = '<div class="muted">Loading events…</div>';
    try {
      let events = await api.events(input.value);
      if (severity.value !== 'all') events = events.filter((e) => e.severity === severity.value);
      if (!events.length) {
        list.innerHTML = '<div class="muted">No events for selected filter.</div>';
        return;
      }
      list.innerHTML = '';
      events.forEach((e) => {
        const div = document.createElement('article');
        div.className = `event ${e.severity === 'danger' ? 'danger' : ''}`;
        div.innerHTML = `<strong>${e.severity.toUpperCase()}</strong> • ${formatTimestamp(e.timestamp)}<br>${e.message}`;
        list.appendChild(div);
      });
    } catch (err) {
      list.innerHTML = `<div class="badge danger">${err.message}</div>`;
    }
  });
})();
