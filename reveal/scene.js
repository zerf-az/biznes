// Progressive enhancement of the two public demos. No access to order or gift data.
(() => {
  const gate = document.querySelector('#gate:not(.go)');
  const start = gate?.querySelector('button.gate-btn');
  const title = gate?.querySelector('.gate-k');
  const name = document.querySelector('.bq-name, .hb-name');
  if (!start || !title || !name || !gate.querySelector('.gate-bot')) return;

  const flower = name.classList.contains('bq-name');
  const theme = flower ? 'rose' : 'wish';
  const copy = {
    az: ['Hər çiçəkdə sənə bir söz var.', 'Bir arzu tut, sonra şamları üfür.'],
    ru: ['В каждом цветке — слова для тебя.', 'Загадай желание и задуй свечи.'],
    en: ['Each flower holds a note for you.', 'Make a wish and blow out the candles.']
  };
  const lang = document.documentElement.lang.split('-')[0];
  if (!copy[lang]) return;
  const style = document.createElement('link');
  style.rel = 'stylesheet';
  style.href = '/reveal/scene.css?v=3';
  const sheet = new Promise((resolve, reject) => {
    style.onload = resolve;
    style.onerror = reject;
  });
  document.head.append(style);

  // Don't add a tab stop or start a second player. Native label activation also
  // preserves the original user gesture for audio and the existing mute control.
  const art = document.createElement('label');
  art.className = 'zr-art';
  art.setAttribute('aria-hidden', 'true');
  const stack = document.createElement('span');
  art.append(stack);
  const images = ['base', 'top'].map(layer => {
    const img = new Image();
    img.alt = '';
    img.draggable = false;
    img.src = '/reveal/' + theme + '-' + layer + '.webp';
    stack.append(img);
    return img;
  });

  // The lightweight renderer already owns hit testing, notes, names and candles.
  // Only load its material layers if that renderer is actually in use.
  const stage = document.querySelector(flower ? '.flat .bunch' : '.flat .f-cake');
  if (stage) {
    const textures = flower ? ['sleeve', 'florets'] : ['patisserie'];
    const load = textures.map(file => {
      const img = new Image();
      img.src = '/reveal/' + file + '.webp';
      return img.decode();
    });
    const flat = stage.closest('.flat');
    const inscription = stage.querySelector(".f-script");
    if (inscription?.style.fontSize) inscription.style.setProperty("--zr-letter", inscription.style.fontSize);
    const fallback = () => { delete flat.dataset.zrPending; };
    flat.dataset.zrPending = '';
    let expired = false;
    let timeout;
    start.addEventListener('click', () => {
      if (flat.hasAttribute('data-zr-pending')) {
        timeout = setTimeout(() => { expired = true; fallback(); }, 1800);
      }
    }, {once: true});
    Promise.all([sheet, ...load]).then(() => {
      clearTimeout(timeout);
      if (!expired) flat.dataset.zrStage = theme;
      fallback();
    }).catch(fallback);
  }

  const hint = document.createElement('p');
  hint.className = 'zr-hint';
  hint.id = 'zr-hint';
  hint.textContent = copy[lang][flower ? 0 : 1];
  const dedication = document.createElement('bdi');
  dedication.className = 'zr-name';
  dedication.textContent = name.textContent;
  const word = document.querySelector('.bq-word');
  if (word) word.setAttribute('role', 'status');

  // Keyboard entry should continue at the newly revealed controls, not at the
  // sample badge. If the visitor moves away, do not take focus back.
  start.addEventListener('click', event => {
    if (event.detail || document.activeElement !== start) return;
    const panel = document.querySelector(flower ? '.bq-hint' : '.cue');
    const action = panel?.querySelector(flower ? '.next-flower' : '.blow-all');
    if (!action) return;
    const ready = () => {
      if (!panel.matches('.on:not(.wish)') || !action.textContent.trim()) return;
      changes.disconnect();
      if (document.activeElement === start || document.activeElement === document.body) {
        action.focus({preventScroll: true});
      }
    };
    const changes = new MutationObserver(ready);
    changes.observe(panel, {attributes:true, attributeFilter:['class'], childList:true, subtree:true});
    ready();
    setTimeout(() => changes.disconnect(), 12000);
  }, {once:true});

  function present() {
    if (!gate.isConnected || gate.classList.contains('go') || !style.sheet) return;
    if (!start.id) start.id = 'zr-open';
    art.htmlFor = start.id;
    title.after(dedication);
    gate.append(art);
    start.before(hint);
    gate.dataset.zr = theme;
    start.setAttribute('aria-describedby', hint.id);
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    function tilt(event) {
      if (reduced.matches) return;
      const x = event.clientX / innerWidth - .5;
      const y = event.clientY / innerHeight - .5;
      stack.style.transform = 'rotateX(' + (-y * 23) + 'deg) rotateY(' + (x * 27) + 'deg)';
    }
    art.addEventListener('pointermove', tilt);
    art.addEventListener('pointerleave', () => { stack.style.transform = ''; });
    art.addEventListener('pointerup', () => { stack.style.transform = ''; });
  }

  // Never restart after an early tap. The sealed entrance also works without JS art.
  Promise.all([sheet, ...images.map(image => image.decode())]).then(present).catch(() => {});
})();
