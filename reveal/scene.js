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
  style.href = '/reveal/scene.css';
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

  const hint = document.createElement('p');
  hint.className = 'zr-hint';
  hint.id = 'zr-hint';
  hint.textContent = copy[lang][flower ? 0 : 1];
  const dedication = document.createElement('bdi');
  dedication.className = 'zr-name';
  dedication.textContent = name.textContent;
  const word = document.querySelector('.bq-word');
  if (word) word.setAttribute('role', 'status');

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

  // In case of a lost connection or a fast tap, never delay or restart the original.
  Promise.all([...images.map(image => image.decode()), new Promise((resolve, reject) => {
    if (style.sheet) resolve();
    else { style.onload = resolve; style.onerror = reject; }
  })]).then(present).catch(() => {});
})();
