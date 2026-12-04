(() => {
  const select = document.getElementById('appearance');
  if (!select) return;
  select.closest('label').hidden = false;
  select.value = document.documentElement.dataset.appearance || 'system';
  select.addEventListener('change', () => {
    const value = select.value;
    if (value === 'system') delete document.documentElement.dataset.appearance;
    else document.documentElement.dataset.appearance = value;
    try { localStorage.setItem('stilllight-appearance', value); } catch (e) {}
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') document.querySelectorAll('.reader-menu[open]').forEach(menu => {
      menu.removeAttribute('open'); menu.querySelector('summary').focus();
    });
  });
})();
