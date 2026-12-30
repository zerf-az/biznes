// Only the native order form decides what to add. No draft, address or message is read here.
(() => {
  const label = { az: 'Qaralama', ru: 'Черновик', en: 'Draft' }[document.documentElement.lang];
  if (!label) return;
  document.addEventListener('click', event => {
    const add = event.target.closest?.('#sifaris button.copy-details');
    const form = add?.closest('#sifaris');
    const proof = form?.querySelector('details.order-proof');
    const title = proof?.querySelector('summary');
    if (!title || !proof.querySelector('pre')) return;

    // Wait for the original action to finish. It removes its own button after
    // consent. A cancelled transfer must never be presented as a completed one.
    requestAnimationFrame(() => {
      if (event.defaultPrevented || !title.isConnected || form.querySelector('.copy-details')) return;
      if (!title.querySelector('.z-draft')) {
        const tag = document.createElement('span');
        tag.className = 'z-draft';
        tag.textContent = label;
        title.append(' ', tag);
      }
      proof.open = true;
      title.focus({preventScroll: true});
      // Keep the editable message immediately above the review. A long letter
      // starts at the heading rather than jumping past its first paragraphs.
      proof.scrollIntoView({block: proof.offsetHeight > innerHeight * .69 ? 'start' : 'center', behavior: 'instant'});
    });
  }, true);
})();
