// The paper sample always points to one public demonstration. Never encode
// the buyer's text, their recipient or a private order into the printed tag.
const samples = {
  az: ['#dil=az', 'Nərgiz'],
  ru: ['#ad=Leyla&dil=ru', 'Leyla'],
  en: ['#ad=Aylin&dil=en', 'Aylin']
};
const lang = document.documentElement.lang;
const input = document.querySelector('#name');
const tag = document.querySelector('#tag');
const open = document.querySelector('#show-tag');
if (samples[lang] && input && tag && open) {
  const [hash, name] = samples[lang];
  const art = tag.querySelector('img');
  const source = '/buket/tag/' + lang;
  tag.querySelector('.tag-target').href = '/numune/buket/' + hash;
  tag.querySelector('.tag-file').href = source + '.pdf';
  art.alt = name + ' · DEMO · ' + lang.toUpperCase();
  function showTag() {
    if (!tag.showModal) return location.assign(source + '.pdf');
    if (!art.hasAttribute('src')) art.src = source + '.png';
    if (!tag.open) tag.showModal();
  }
  open.addEventListener('click', showTag);
  document.querySelector('#tag-close').addEventListener('click', () => tag.close());
  tag.addEventListener('close', () => {
    if (location.hash === '#qr') {
      history.replaceState(history.state, '', location.pathname + location.search);
      open.focus();
    }
  });
  if (location.hash === '#qr' && !document.querySelector('#stage iframe')) showTag();

  // Reuse the native editor, preview and order flow. A URL fragment stays
  // in the browser. The home page consumes it once the editor is ready.
  function write() {
    const home = lang === 'az' ? '/?l=az' : '/' + lang + '/';
    const fragment = new URLSearchParams({write: 'buket'});
    const value = input.value.replace(/[<>"'&]/g, '').trim();
    if (value) fragment.set('ad', value);
    location.assign(home + '#' + fragment);
  }
  document.querySelectorAll('[data-write]').forEach(button => {
    button.addEventListener('click', write);
    button.hidden = false;
  });
  document.querySelector('.ribbon-tools').hidden = false;
}
