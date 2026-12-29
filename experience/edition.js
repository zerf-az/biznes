// Progressive enhancement. Keep the site's own controls, state, URLs and dialogs.
(() => {
  const lang = document.documentElement.lang
  const t = (az,ru,en) => ({az,ru,en}[lang] || az)
  const titles = [
    [t('Güllər solanda da','Когда цветы завянут,','When flowers fade,'),
     t('sözlərin qalır.','слова останутся.','your words stay.')],
    [t('Uzaqda olsan da,','Даже издалека','Miles apart,'),
     t('şamları birgə üfürün.','можно быть рядом.','one birthday wish.')],
    [t('İki nəfər.','Двое.','Two people.'),
     t('Bir hekayə.','Одна история.','One story.')]
  ]
  const tiers = [
    t('Ad və öz sözlərin','Имя и твои слова','A name and your words'),
    t('Şəkil, məktub və səsin','Фото, письмо и твой голос','A photo, letter and your voice'),
    t('Beş fəsildə hekayəniz','Ваша история в пяти главах','Your story in five chapters')
  ]
  const el = (tag,cls,text='') => {
    const node = document.createElement(tag)
    node.className=cls
    node.textContent=text
    return node
  }
  function setup(root){
    const art=root.querySelector('.letter-art')
    const invitation=root.querySelector('.invitation')
    const grid=root.querySelector('.letter-layout')
    const tabs=root.querySelectorAll('.letter-tabs button')
    const shelf=document.getElementById('numuneler')
    if(!art || !grid || !invitation || !shelf || tabs.length!==3 ||
      !art.querySelector('.inscription strong') || !root.querySelector('.letter-field')) return
    const title=el('h1','ed-heading')
    invitation.before(title)
    const prompt=el('span','ed-open',t('Aç','Открыть','Open')+'  →')
    prompt.setAttribute('aria-hidden','true')
    art.append(prompt)
    function select(){
      const index=Math.max(0,[...tabs].findIndex(x=>x.getAttribute('aria-pressed')==='true'))
      const [top,bottom]=titles[index]
      title.replaceChildren(top,el('em','',bottom))
      art.dataset.scene=['flowers','cake','story'][index]
    }
    const name = art.querySelector('.inscription strong')
    function formatName(){
      name.toggleAttribute('data-long',name.textContent.length>10)
    }
    formatName()
    new MutationObserver(formatName).observe(name,{characterData:true,childList:true,subtree:true})
    select()
    new MutationObserver(select).observe(root,{attributes:true,attributeFilter:['data-gift']})
    const bar=el('div','ed-prices')
    tiers.forEach((label,i)=>{
      const link=el('a','')
      link.href='#qiymet'
      link.append(el('b','',[5,10,17][i]+' ₼'),el('span','',label))
      link.onclick=()=>{
        const choices=[...document.querySelectorAll('#qiymet button')].filter(b=>b.textContent.includes('₼'))
        if(choices.length===3) choices[i].click()
      }
      bar.append(link)
    })
    grid.after(bar)
    const more=el('button','ed-all',t('Bütün nümunələr','Все примеры','All examples'))
    more.type='button'
    more.setAttribute('aria-controls',shelf.id)
    bar.after(more)
    function expand(open){
      shelf.classList.toggle('ed-folded',!open)
      more.setAttribute('aria-expanded',String(open))
    }
    more.onclick=()=>expand(more.getAttribute('aria-expanded')!=='true')
    expand(Boolean(location.hash || new URLSearchParams(location.search).has('card')))
    document.addEventListener('click',e=>{
      if(e.target.closest('a[href="#numuneler"]')) expand(true)
    },true)
    window.addEventListener('hashchange',()=>{if(location.hash==='#numuneler') expand(true)})
    root.classList.add('ed')
  }
  // The CMS snapshot is replaced by React on first load.
  let current
  function mount(){
    const root=document.querySelector('#top.welcome')
    if(root && root!==current){current=root; setup(root)}
  }
  new MutationObserver(mount).observe(document.getElementById('root'),{childList:true,subtree:true})
  mount()

  // Only style the rendered same-origin sample inside the site's preview.
  document.addEventListener('load',event=>{
    const f=event.target
    if(!(f instanceof HTMLIFrameElement) || !f.contentDocument ||
       new URL(f.src,location.href).pathname!=='/numune/buket/') return
    const doc=f.contentDocument
    if(!doc.querySelector('.bq-kart') || doc.getElementById('ed-spacing')) return
    const style=el('style','','.bq-hint.on{bottom:calc(82px + env(safe-area-inset-bottom))!important}.bq-kart.on{bottom:calc(14px + env(safe-area-inset-bottom))!important}')
    style.id='ed-spacing'
    doc.head.append(style)
  },true)
})()
