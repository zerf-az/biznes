// The site owns navigation, pricing, data and orders. Only edit the public captions.
(() => {
  const lang = document.documentElement.lang.split('-')[0];
  const strings = {
    az: {
      start: '5 ₼-dan', story: '17 ₼',
      title: ['Sözlərini', 'hədiyyə et.'],
      intro: ['Üç çiçəkdə üç xatirə gizlət.', 'Adı tortun üstündədir. Şamları üfürə bilər.', 'Şəkillərinizi və məktubunu birləşdir.'],
      gifts: ['Hər çiçəkdə bir qeyd.', 'Şamları üfürüb söndür.', 'Şəkillər, tarixlər və məktub.'],
      album: 'Şəkilləriniz və məktubun beş fəsildə.',
      video: 'Video · 25 saniyə',
      steps: [
        ['WhatsApp-da yaz', 'Kimə, nə demək istəyirsən? Şəkilləri sonra göndərə bilərsən.'],
        ['Açıqcanı yoxla', 'Sadə və Şəkilli bir günə, Hekayə 2–3 günə hazırlanır. Düzəlişləri de.'],
        ['Linki göndər', 'İstədiyin vaxt, hətta gecə yarısı.'],
        ['O açır', 'Zərfdə öz adı, içində sənin sözlərin.']
      ],
      prices: 'Qiymətlər', order: 'Bildiklərini yaz. Qalanını WhatsApp-da danışarıq.',
      trust: 'Sifariş şərtləri', free: 'Mini zərf', mini: 'Ad və bir cümlə yaz. Link dərhal hazırdır.',
      extra: ['Ad və mətn', 'Foto və səs', '5 fəsil · ≈5 dəq.']
    },
    ru: {
      start: 'от 5 ₼', story: '17 ₼',
      title: ['Подари', 'свои слова.'],
      intro: ['Спрячь три записки в букете.', 'Именной торт со свечами, которые можно задуть.', 'Собери ваши фото и письмо в историю.'],
      gifts: ['Записки в цветах.', 'Задуй свечи на экране.', 'Фото, даты и письмо.'],
      album: 'Ваши фото и письмо в пяти главах.',
      video: 'Видео · 25 секунд',
      steps: [
        ['Напиши в WhatsApp', 'Кому и что хочешь сказать? Фото можно прислать позже.'],
        ['Проверь открытку', '«Простой» и «С фото» — день, «История» — 2–3 дня. Скажи, что поправить.'],
        ['Отправь ссылку', 'Когда захочешь, хоть в полночь.'],
        ['Момент открытия', 'На конверте — имя, внутри — твои слова.']
      ],
      prices: 'Пакеты и цены', order: 'Заполни, что знаешь. Остальное — в WhatsApp.',
      trust: 'Условия заказа', free: 'Мини-конверт', mini: 'Впиши имя и одну фразу. Ссылка готова сразу.',
      extra: ['Имя и текст', 'Фото и голос', '5 глав · ≈5 мин']
    },
    en: {
      start: 'From 5 ₼', story: '17 ₼',
      title: ['A gift in', 'your words.'],
      intro: ['Hide three notes in a bouquet.', 'A cake with their name and candles to blow out.', 'Turn your photos and a letter into a story.'],
      gifts: ['A note in every flower.', 'Blow out the candles.', 'Photos, dates and a letter.'],
      album: 'Your photos and letter in five chapters.',
      video: 'Video · 25 seconds',
      steps: [
        ['Message us on WhatsApp', 'Who is it for? What would you like to say? Photos can wait.'],
        ['Review your card', 'Simple and With photos take a day, Story takes 2–3 days. Ask for changes.'],
        ['Send the link', 'Whenever you like, even at midnight.'],
        ['They open it', 'Their name on the envelope, your words inside.']
      ],
      prices: 'Plans and prices', order: 'Fill in what you know. We’ll discuss the rest on WhatsApp.',
      trust: 'Order details', free: 'Mini envelope', mini: 'Add a name and one line. Your link is ready to send.',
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

    // Match the static invitation after the application mounts. The live region
    // follows its existing gift switch. Leave editable fields and offers alone.
    const caption = (node, text) => {
      if (node?.childNodes.length === 1 && node.firstChild.nodeType === Node.TEXT_NODE && text) {
        node.firstChild.data = text;
      }
    };
    const heading = hero.querySelector('.invitation h1');
    if (heading?.firstChild.nodeType === Node.TEXT_NODE && heading.querySelector('br + em')) {
      heading.firstChild.data = strings.title[0];
      caption(heading.querySelector('em'), strings.title[1]);
    }
    const describe = () => caption(hero.querySelector('.intro-copy'), strings.intro[gifts.indexOf(hero.dataset.gift)]);
    describe();
    new MutationObserver(describe).observe(hero, {attributes:true, attributeFilter:['data-gift']});
    const album = document.querySelector('#xatire h2 + p');
    if (album?.textContent.includes('994')) caption(album, strings.album);
    caption(document.querySelector('#nece .vq-sub'), strings.video);
    const steps = document.querySelectorAll('#nece ol > li > button > span + span');
    if (steps.length === 4) steps.forEach((step,i) => {
      if (step.children.length === 2) strings.steps[i].forEach((text,k) => caption(step.children[k], text));
    });
    caption(document.querySelector('#qiymet .vq-h2'), strings.prices);
    caption(document.querySelector('#sifaris .vq-sub'), strings.order);
    caption(document.querySelector('#sifaris + section .vq-kick + h2'), strings.trust);
    caption(document.querySelector('#pulsuz h2'), strings.free);
    caption(document.querySelector('#pulsuz h2 + p'), strings.mini);

    // A deliberate hand-off from /buket/ uses the site's existing name fragment.
    // Wait for the interactive shelf (absent from the initial static markup).
    if (hero.dataset.gift === 'buket' && /^#write=buket(?:&ad=[^&]*)?$/.test(location.hash)) {
      history.replaceState(history.state, '', location.pathname + location.search);
      hero.querySelector('button.ink-link')?.click();
    }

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
