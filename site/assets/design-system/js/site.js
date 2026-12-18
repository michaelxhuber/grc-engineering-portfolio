/* Deferred companion to the inline theme-head.js. No dependencies. */
(() => {
  const root = document.documentElement;
  const radio = document.querySelector(`input[name="theme"][value="${root.dataset.theme || 'auto'}"]`);
  if (radio) radio.checked = true;
  addEventListener('change', ({ target }) => {
    if (target.name !== 'theme' || !['light', 'dark', 'auto'].includes(target.value)) return;
    root.dataset.theme = target.value;
    try { localStorage.setItem('theme', target.value); } catch {}
  });
})();

// CSS :has() owns visibility. The HTML supplies the initial build-time count.
for (const form of document.querySelectorAll('form[data-filter]')) {
  const output = form.querySelector('output');
  if (!output) continue;
  const rows = [...document.querySelectorAll(form.dataset.filter)];
  const count = () => {
    const shown = rows.filter(row => row.checkVisibility()).length;
    output.value = shown === rows.length ? shown : `${shown} of ${rows.length}`;
  };
  form.addEventListener('change', count);
  form.addEventListener('click', event => {
    const chip = event.target.closest('[data-clear]');
    if (!chip) return;
    const input = document.getElementById(chip.dataset.clear);
    if (!input) return;
    input.checked = false;
    count();
    const next = [...form.querySelectorAll('[data-clear]')].find(button => button.checkVisibility());
    (next || input).focus();
  });
  addEventListener('pageshow', count);
  count();
}
