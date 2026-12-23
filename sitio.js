(function(){
const CLAVE='qfdv-leidos';
let leidos=[];try{leidos=JSON.parse(localStorage.getItem(CLAVE))||[]}catch(e){}
if(!Array.isArray(leidos))leidos=[];
const guardar=()=>{try{localStorage.setItem(CLAVE,JSON.stringify(leidos))}catch(e){}};
// Capítulo: se marca como leído al llegar al final.
const cap=document.body.dataset.cap,paso=document.querySelector('.paso');
if(cap&&paso&&'IntersectionObserver'in window){let bajo=false;addEventListener('scroll',()=>bajo=true,{once:true,passive:true});
  new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)&&(bajo||scrollY>0)&&!leidos.includes(cap)){leidos.push(cap);guardar()}}).observe(paso)}
// Índice lateral.
const enl=[...document.querySelectorAll('nav.indice a')];
if(enl.length){const tit=enl.map(a=>document.getElementById(decodeURIComponent(a.hash.slice(1))));
  const marcar=()=>{let k=-1;tit.forEach((t,i)=>{if(t&&t.getBoundingClientRect().top<160)k=i});enl.forEach((a,i)=>{a.classList.toggle('aqui',i===k);i===k?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current')})};
  addEventListener('scroll',marcar,{passive:true});marcar()}
// Copiar peticiones.
document.querySelectorAll('.peticion button').forEach(b=>b.addEventListener('click',async()=>{
  const q=b.parentNode.querySelector('blockquote'),t=[...q.children].map(e=>e.textContent.trim()).join('\n\n');
  let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){ok=false;const r=document.createRange();r.selectNodeContents(q);const s=getSelection();s.removeAllRanges();s.addRange(r)}
  b.textContent=ok?'Petición copiada':'Texto seleccionado: cópialo con el teclado';setTimeout(()=>b.textContent='Copiar petición',2500)}));
// Portada: la tubería se vuelve sólida con cada capítulo leído.
const rec=document.querySelector('.recorrido');if(!rec)return;
const items=[...rec.querySelectorAll('li[data-cap]')],tubo=rec.querySelector('.tubo'),caja=tubo.parentNode,cuenta=document.getElementById('cuenta'),olvidar=document.getElementById('olvidar'),seguir=document.getElementById('seguir');
const inicio=seguir.getAttribute('href'),texto=seguir.textContent;
function pintar(){
  const o=caja.getBoundingClientRect();tubo.textContent='';let y=0,n=0;
  items.forEach((li,i)=>{const hecho=leidos.includes(li.dataset.cap),b=i===items.length-1?o.height:li.getBoundingClientRect().bottom-o.top,t=document.createElement('i');
    if(hecho)n++;li.classList.toggle('hecho',hecho);t.className=hecho?'lleno':'';t.style.top=y+'px';t.style.height=(b-y)+'px';tubo.append(t);y=b});
  const sig=items.find(li=>!leidos.includes(li.dataset.cap));
  if(n&&sig){seguir.href=sig.querySelector('a').getAttribute('href');seguir.textContent='Seguir en el capítulo '+Number(sig.dataset.cap)}else{seguir.setAttribute('href',inicio);seguir.textContent=texto}
  cuenta.textContent=n===0?'La línea punteada es lo especificado. Cada capítulo que terminas vuelve sólido un tramo, hasta llegar a la persona.':n<15?'Llevas '+n+' de 15 capítulos. La tubería se completa cuando los terminas.':'Llegaste. Ahora te toca hacerlo en tu proyecto.';
  olvidar.hidden=!n}
olvidar.addEventListener('click',()=>{leidos=[];guardar();pintar()});
addEventListener('resize',pintar);addEventListener('pageshow',()=>{try{leidos=JSON.parse(localStorage.getItem(CLAVE))||[]}catch(e){}pintar()});
if(document.fonts)document.fonts.ready.then(pintar);pintar();
})();
