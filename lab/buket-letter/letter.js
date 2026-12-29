'use strict';
const $=s=>document.querySelector(s), ids=Object.keys(moments), query=new URLSearchParams(location.search);
let lang=Object.hasOwn(words,query.get('l'))?query.get('l'):'az';
let id=ids.includes(query.get('s'))?query.get('s'):'tea';
let edited=false, values, copy;
const stable=()=>[moments[id].to,moments[id].by,...moments[id][lang]];
const inputs=[26,26,32,32,32,32].map((limit,i)=>{
 const label=document.createElement('label'),input=document.createElement('input');
 input.required=true;input.maxLength=limit;input.autocomplete='off';
 label.append(document.createElement('span'),input);$('#fields').append(label);
 input.oninput=()=>input.setCustomValidity('');
 return input;
});
const put=(s,t)=>$(s).textContent=t;
function showLetter(open,focus=true) {
 $('#opened').hidden=!open;$('#cover').hidden=open;
 if(open){
   const desc={az:['Limonlu iki stəkan çay','Dəniz kənarında iki nəfər','Açıq kitab və fincan'],ru:['Два стакана чая с лимоном','Двое у моря','Раскрытая книга и чашка'],en:['Two glasses of tea with lemon','Two people by the sea','An open book and a cup']};
   $('#memory').alt=desc[lang][ids.indexOf(id)];
   $('#memory').src='../../foto/'+moments[id].pic+'.jpg';
 }
 if(focus) {
   window.scrollTo(0,0);
   $(open?'article h1':'h1').focus({preventScroll:true});
 }
}
function render(){
 const [name,by,place,...lines]=values;
 put('.address strong',name);
 $('.address').dataset.size=name.length>16?'long':name.length>8?'medium':'short';
 put('.address small',copy[27]);
 put('#from',lang==='az'?by+' '+copy[3]:copy[3]+' '+by);
 put('article h1',name+',');put('#place',place);
 put('#letter',lines.join('\n'));put('.sign i',by);
 put('.brand span',edited?copy[26]:'DEMO');
 $('#unseal').setAttribute('aria-label',copy[2]+' · '+name);
}
function load(first=false){
 copy=words[lang];document.documentElement.lang=lang;values=stable();edited=false;
 document.title='Zərf · Buket · '+copy[5];
 $('nav').setAttribute('aria-label',copy[20]);
 document.querySelectorAll('nav button').forEach(b=>b.setAttribute('aria-pressed',String(b.lang===lang)));
 for(const [sel,n] of [['h1 span',0],['h1 i',1],['#unseal .cta',2],['#replay',28],['#edit',6],['#next',21],['#title',6],['#notice',15],['form .cta',13],['#copy',16],['#live',18],['#explain',19]])put(sel,copy[n]);
 $('#close').setAttribute('aria-label',copy[14]);
 $('textarea').setAttribute('aria-label',copy[16]);
 $('#live').href='https://zerf.store/'+(lang==='az'?'':lang+'/')+'#top';
 inputs.forEach((input,i)=>{input.previousElementSibling.textContent=copy[7+i]});
 render();showLetter(false,!first);
}
function change(next,l){
 if(edited&&!confirm(copy[25]))return;
 id=next;lang=l;
 if(location.protocol!=='file:')history.replaceState(null,'','?s='+id+'&l='+lang);
 load();
}
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{if(lang!==b.lang)change(id,b.lang)});
$('#next').onclick=()=>change(ids[(ids.indexOf(id)+1)%ids.length],lang);
$('#unseal').onclick=()=>showLetter(true);
$('#replay').onclick=()=>showLetter(false);
function clearCopy(){put('[role=status]','');$('textarea').hidden=true;$('textarea').value=''}
$('#edit').onclick=()=>{
 inputs.forEach((input,i)=>{input.value=values[i];input.setCustomValidity('')});
 clearCopy();$('dialog').showModal();$('dialog').scrollTop=0;
};
$('#close').onclick=()=>$('dialog').close();
$('form').oninput=clearCopy;
function read(){
 inputs.forEach(e=>e.setCustomValidity(e.value.trim()?'':copy[23]));
 return $('form').reportValidity()?inputs.map(e=>e.value.trim()):null;
}
$('form').onsubmit=e=>{
 e.preventDefault();const data=read();if(!data)return;
 values=data;edited=JSON.stringify(data)!==JSON.stringify(stable());
 $('dialog').close();render();showLetter(false);
};
$('#copy').onclick=async()=>{
 const data=read();if(!data)return;const text=data.slice(3).join('\n');
 try{await navigator.clipboard.writeText(text);put('[role=status]',copy[17])}
 catch{const el=$('textarea');el.hidden=false;el.value=text;el.select();put('[role=status]',copy[24])}
};
if((query.has('s')&&!ids.includes(query.get('s'))) || query.getAll('s').length>1){
 document.querySelector('main').textContent='Demo mövcud deyil · Пример недоступен · Sample unavailable';
 document.querySelector('header').hidden=true;
 document.querySelector('footer').hidden=true;
}else load(true);
