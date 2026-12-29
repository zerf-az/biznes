// These labels explain existing controls. The site owns all navigation, data and orders.
(() => {
  const lang = document.documentElement.lang.split('-')[0];
  const strings = {
    az: {
      start: '5 ₼-dan', story: '17 ₼',
      gifts: ['Ürək sözlərin', 'Bir arzu tut', 'Birlikdə keçən günlər'],
      extra: ['Ad və mətn', 'Foto və səs', '5 fəsil · ≈5 dəq.']
    },
    ru: {
      start: 'от 5 ₼', story: '17 ₼',
      gifts: ['Сказать о важном', 'Загадать желание', 'Вспомнить вместе'],
      extra: ['Имя и текст', 'Фото и голос', '5 глав · ≈5 мин']
    },
    en: {
      start: 'From 5 ₼', story: '17 ₼',
      gifts: ['Say thank you', 'Make a wish', 'Look back together'],
      extra: ['Name and note', 'Photos & voice', '5 chapters · ≈5 min']
    }
  }[lang];
  if (!strings || !document.querySelector('link[href^="/salon/choice.css"]')?.sheet) return;
  const gifts = ['buket','ad-gunu','hekaye'];
  const packs = ['sade','sekilli','hekaye'];
  const label = (parent, cls, text) => {
    if (parent.querySelector('.' + cls)) return;
    const node = document.createElement('span');
    node.className = cls;
    node.textContent = text;
    parent.append(node);
  };

  function decorate() {
    const hero = document.querySelector('.welcome[data-gift]');
    const tabs = hero?.querySelectorAll('.letter-tabs > button');
    const switcher = document.querySelector('#qiymet .price-switch');
    const grid = document.querySelector('#numuneler .shelf-grid');
    if (tabs?.length !== 3 || !switcher || !grid) return false;
    const buttons = [...switcher.querySelectorAll(':scope > button')];
    const products = [...document.querySelectorAll('#qiymet .price-grid > [data-pack]')];
    // Fail closed if the commercial offer or the original page structure changes.
    if (products.length !== 3 || buttons.length !== 3 ||
        products.some((p,i) => p.dataset.pack !== packs[i]) ||
        buttons.some((b,i) => b.querySelector('strong')?.textContent.replace(/\s/g,'') !== ['5₼','10₼','17₼'][i])) return true;
    const amount = i => i === 2 ? strings.story : strings.start;
    tabs.forEach((b,i) => label(b, 'z-amount', amount(i)));
    buttons.forEach((b,i) => label(b, 'z-extra', strings.extra[i]));
    hero.classList.add('z-choice');
    switcher.classList.add('z-compare');

    // The price link on a five-chapter story used to show the basic tab on mobile.
    // Only move the comparison on explicit navigation. Never select an order.
    hero.addEventListener('click', event => {
      if (!event.target.closest('.letter-terms a[href="#qiymet"]') ||
          event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button) return;
      const i = gifts.indexOf(hero.dataset.gift);
      if (i === -1 || !switcher.offsetWidth) return;
      const tab = buttons[i === 2 ? 2 : 0];
      if (tab.getAttribute('aria-pressed') === 'false') tab.click();
    });
    // Annotate only the three known sample links, including after a search is cleared.
    function captions() {
      const links = [...grid.querySelectorAll(':scope > article > .shelf-item')];
      const featured = links.length === 6 && gifts.every((v,i) => links[i].pathname === '/numune/' + v + '/');
      grid.classList.toggle('z-trio', featured);
      if (!featured) return;
      for (let i=0; i<3; i++) {
        label(links[i], 'z-purpose', strings.gifts[i]);
        label(links[i], 'z-quote', amount(i));
        const caption = links[i].querySelector('.z-quote');
        const open = links[i].querySelector('.shelf-photo > span');
        if (open && !caption.firstElementChild) caption.append(open.cloneNode(true));
      }
    }
    captions();
    new MutationObserver(captions).observe(grid,{childList:true});
    return true;
  }
  // Wait for the original dynamic sections, leaving the static first paint usable.
  const root = document.getElementById('root');
  if (root && !decorate()) {
    const ready = new MutationObserver(() => { if (decorate()) ready.disconnect(); });
    ready.observe(root,{childList:true,subtree:true});
    setTimeout(() => ready.disconnect(),12000);
  }
})();
