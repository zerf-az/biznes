const params = new URLSearchParams(location.search)
const langs = ['az','ru','en']
const i = Math.max(0,langs.indexOf(params.get('lang')))
const lang = langs[i]
const t = (az,ru,en) => [az,ru,en][i]
const main = document.querySelector('main')
const views = ['home','buket','print']
const view = views.includes(params.get('view')) ? params.get('view') : 'home'
const url = (v,l=lang) => '?lang='+l+'&view='+v
document.documentElement.lang = lang
document.querySelector('nav').innerHTML = langs.map(l =>
  `<a lang="${l}" href="${url(view,l)}" ${lang===l?'aria-current="page"':''}>${l.toUpperCase()}</a>`).join('')
const demo = 'https://zerf.store/numune/'
const back = `<a class="back" href="${url('home')}">← ${t('Seçimə qayıt','К выбору','Back to gifts')}</a>`
if(view==='home'){
 const cards = [
 ['buket',t('Buket','Букет','Bouquet'),t('Anama «sağ ol» demək istəyirəm. Güllərin üstündəki QR məktubumu açır.','Хочу поблагодарить маму. QR на цветах откроет моё письмо.','To thank Mum. A QR on her flowers opens my letter.'),url('buket')],
 ['hekaye',t('Hekayə','Наша история','Our story'),t('İlk görüşümüzü xatırladım. Şəkillər, tarixlər və ikimizə aid bir məktub.','Хочу напомнить о первом свидании. Наши фото, даты и письмо.','To take us back to our first date with photos, dates and a letter.')],
 ['ad-gunu',t('Ad günü','День рождения','Birthday'),t('Dostum uzaqdadır. Adı tortun üstündədir, şamları özü üfürür.','Друг далеко. На торте его имя, а свечи он задует сам.','For a friend far away. Their name on a cake, candles to blow out.')]
 ]
 main.innerHTML = `<h1>${t('Kimə nə demək istəyirsən?','Кому и что ты хочешь сказать?','Who’s it for, and what would you like to say?')}</h1>
 <div class="grid">${cards.map(([id,name,text,href])=>`<a class="tile" href="${href||demo+id+'/?dil='+lang}"><img alt="" src="${id}.webp"><span class="copy"><strong>${name}</strong>${text}</span><span class="arrow" aria-hidden="true">→</span></a>`).join('')}</div>
 <div class="end"><a href="${url('print')}">${t('Çap üçün QR','QR для печати','Print a QR')}</a><a href="https://zerf.store/${lang==='az'?'':lang+'/'}">${t('Bütün nümunələr','Все примеры','All examples')} →</a></div>`
}else if(view==='buket'){
 main.innerHTML = `<article><img class="gift" alt="" src="buket.webp"><h1>${t('Anama','Маме','For Mum')}</h1>
 <div id="letter"><button>${t('Məktubu aç','Открыть письмо','Open the letter')}</button></div></article>`
 document.querySelector('button').onclick = ()=>{
  document.querySelector('#letter').innerHTML = `<div class="note" tabindex="-1"><p>${t('İmtahan səhəri ayaqqabımın bağını üç dəfə açıb bağladım. Sən bir dəfə də «tələs» demədin.','Утром перед экзаменом я трижды перевязывала шнурки. Ты ни разу не сказала «скорее».','The morning of my exam I tied my shoes three times. You never once said “hurry up.”')}</p>
  <p>${t('Sadəcə yanıma oturdun. Ana, o beş dəqiqə üçün sağ ol.','Ты просто села рядом. Мам, спасибо за те пять минут.','You just sat down beside me. Mum, thank you for those five minutes.')}</p><p>${t('Sənin Leylan','Твоя Лейла','Love, Leyla')}</p></div>
  <details><summary>${t('Mən o günü belə xatırlayıram…','А я помню тот день так…','The way I remember it…')}</summary>
  <p>${t('Bu qaralamanı yalnız bu ekranda görmək olar. Leylaya göndərilmir. Bağlayanda silinir.','Черновик виден только на этом экране. Лейла его не получит. При закрытии он сотрётся.','This draft is only on this screen. Leyla won’t receive it. Closing deletes it.')}</p>
  <label>${t('Özüm üçün yazım','Записать для себя','Write for myself')}<textarea rows="3" maxlength="400" autocomplete="off" spellcheck="false"></textarea></label>
  <button>${t('Sil və bağla','Стереть и закрыть','Erase and close')}</button></details>`
  const details = document.querySelector('details')
  const clear = ()=>{document.querySelector('textarea').value=''}
  details.ontoggle=()=>{if(!details.open) clear()}
  details.querySelector('button').onclick=()=>{clear();details.open=false;details.querySelector('summary').focus()}
  window.addEventListener('pagehide',clear)
  document.querySelector('.note').focus({preventScroll:true})
 }
}else{
 main.innerHTML = back+`<article><h1>${t('Sınaq kartları','Пробные бирки','Test cards')}</h1>`+
 ['owner','public'].map((key,n)=>`<h2>${n?t('Açıq nümunə','Публичное демо','Public sample'):t('Anama · yalnız sahib üçün','Маме · только для владельца','For Mum · owner only')}</h2>
 <p>${n?t('Mövcud nümunədə sifariş keçidi var.','В существующем примере есть ссылка на заказ.','The existing sample includes an order link.'):t('ChatGPT hesabına giriş tələb olunur.','Нужен доступ к этому preview в ChatGPT.','Requires access to this ChatGPT preview.')}</p>
 <a href="${n?demo+'buket/':url('buket','az')}"><img class="qr" src="${key}.png" alt="${t('Nümunəni aç','Открыть пример','Open sample')}"></a>
 <p><a class="cta" href="${key}.pdf">PDF · 65 × 95 mm · ${key}</a></p>`).join('')+'</article>'
}
document.title = main.querySelector('h1').textContent+' · Zərf'
