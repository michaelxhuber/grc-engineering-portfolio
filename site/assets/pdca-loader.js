/* Removes the PDCA loading symbol once the page has loaded. */
(function () {
  function done() { document.documentElement.classList.remove('is-loading'); }
  if (document.readyState === 'complete') done(); else window.addEventListener('load', done);
})();
