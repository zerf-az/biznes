// Enrich the public Hekayə reader. No storage, new media requests or order data.
(() => {
  const cover = document.getElementById('cover');
  const open = cover?.querySelector('button#open');
  const page = document.querySelector('#story .c1-top');
  const photos = document.querySelector('#story .c-foto');
  const letter = document.querySelector('#story .c-mektub');
  const lang = document.documentElement.lang.split('-')[0];
  const copy = {
    az: ['Fotolara bax', 'Məktubu oxu'],
    ru: ['К фотографиям', 'Прочитать письмо'],
    en: ['See the photos', 'Read the letter']
  }[lang];
  if (!open || !page || !photos || !letter || !copy || cover.classList.contains('go')) return;
  const css = document.createElement('link');
  css.rel = 'stylesheet';
  css.href = '/salon/memory.css?v=1';
  css.onload = () => {
    if (!cover.isConnected || cover.classList.contains('go')) return;
    const fall = cover.querySelector('.cv-fall');
    const face = fall?.querySelector('.cv-env');
    if (face && !cover.querySelector('canvas#env')) {
      face.style.setProperty('--letters', Math.max(12, Array.from(face.textContent.trim()).length));
      const folder = document.createElement('label');
      folder.className = 'zs-folder';
      folder.htmlFor = open.id;
      folder.setAttribute('aria-hidden','true');
      for (const layer of ['sides','pocket','seal']) {
        const piece = document.createElement('span');
        piece.className = 'zs-' + layer;
        folder.append(piece);
      }
      fall.append(folder);
      fall.classList.add('zs-fall');
    }
    const source = photos.querySelector('.pol img');
    if (!source) return;
    const still = document.createElement('img');
    still.alt = '';
    still.draggable = false;
    const strip = document.createElement('div');
    strip.className = 'zs-strip';
    function destination(section, title, cls) {
      const btn = document.createElement('button');
      btn.className = cls;
      btn.type = 'button';
      btn.textContent = title;
      btn.addEventListener('click', () => {
        const heading = section.querySelector('h2');
        if (heading) {
          heading.tabIndex = -1;
          heading.focus({preventScroll:true});
        }
        const top = section.getBoundingClientRect().top + scrollY;
        // Jump to a chapter directly. An animated scroll crosses other full-screen scenes.
        window.scrollTo({top,behavior:'instant'});
      });
      strip.append(btn);
      return btn;
    }
    const photo = destination(photos,copy[0],'zs-print');
    photo.prepend(still);
    destination(letter,copy[1],'zs-read');
    // Only an already loaded, same-origin album photo or a local editor image.
    // No picture on the sealed surface, or if an image has failed to load.
    function prepare() {
      if (cover.classList.contains('go') || !source.complete || !source.naturalWidth) return;
      const src = source.currentSrc || source.src;
      const url = new URL(src, document.baseURI);
      if (!(url.origin === location.origin || src.startsWith('data:image/'))) return;
      still.src = src;
      still.decode().then(() => {
        if (!page.isConnected || cover.classList.contains('go') || still.src !== src) return;
        if (!strip.isConnected) page.append(strip);
        page.classList.add('zs-first');
      }).catch(() => strip.remove());
    }
    source.addEventListener('load',prepare);
    prepare();
    open.addEventListener('click',() => {
      source.removeEventListener('load',prepare);
      if (still.src && still.src !== (source.currentSrc || source.src)) strip.remove();
    },{once:true});
  };
  document.head.append(css);
})();
