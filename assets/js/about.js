(async function initAbout() {
  const mount = document.getElementById('about-meta');
  try {
    const health = await api.health();
    mount.innerHTML = `<p><strong>API:</strong> ${health.api}</p><p><strong>Mode:</strong> ${health.mode}</p>`;
  } catch (err) {
    mount.innerHTML = `<p class="badge danger">Unable to load API metadata: ${err.message}</p>`;
  }
})();
