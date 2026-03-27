function formatTimestamp(iso) {
  if (!iso) return 'N/A';
  const d = new Date(iso);
  return Number.isNaN(d.valueOf()) ? iso : d.toLocaleString();
}

function stateMessage(el, msg, className = 'muted') {
  el.className = className;
  el.textContent = msg;
}
