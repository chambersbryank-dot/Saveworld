/* Oct 24 2026: Courses (scripts/build-courses.py). Quizzes with instant feedback, flashcards, progress in localStorage (this browser only). */
(function(){var root=document.querySelector('.crs[data-course]');if(!root)return;root.classList.add('crs-js');
var U={};try{U=JSON.parse(root.dataset.ui||'{}')}catch(e){}function t(k,o){var s=U[k]||k;for(var p in o)s=s.split('{'+p+'}').join(o[p]);return s}
var KEY='sp-course:'+root.dataset.course,S;try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){S={}}S.done=S.done||{};S.quiz=S.quiz||{};
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}prog()}
var boxes=root.querySelectorAll('[data-done]');
function prog(){var n=boxes.length,d=0;boxes.forEach(function(b){if(S.done[b.dataset.done])d++});var p=root.querySelector('.crs-prog');if(!p)return;
 var q=Object.keys(S.quiz).map(function(k){return k+' '+S.quiz[k]}).join(', ');p.querySelector('progress').value=n?Math.round(100*d/n):0;
 p.querySelector('.crs-prog-t').textContent=t('{d} of {n} units and labs done ({p}%).',{d:d,n:n,p:n?Math.round(100*d/n):0})+(q?t(' Best quiz scores: {q}.',{q:q}):'')}
boxes.forEach(function(b){b.checked=!!S.done[b.dataset.done];b.addEventListener('change',function(){S.done[b.dataset.done]=b.checked;save()})});
root.querySelectorAll('.crs-quiz').forEach(function(f){var id=f.dataset.quiz,fs=f.querySelectorAll('fieldset'),sc=f.querySelector('.crs-qs');
 function score(){var r=0,a=0;fs.forEach(function(x){if(x.dataset.ans!=null){a++;if(x.dataset.ans===x.dataset.ok)r++}});
  sc.textContent=a?(t('Score: {r} of {n}',{r:r,n:fs.length})+(a<fs.length?t(' (answered {a})',{a:a}):'')):'';if(a===fs.length){var tt=r+'/'+fs.length,old=S.quiz[id];
  if(!old||parseInt(old)<r)S.quiz[id]=tt;save()}}
 fs.forEach(function(x){x.addEventListener('change',function(e){var v=e.target.value,fb=x.querySelector('.crs-fb'),why=x.querySelector('.crs-why').textContent;
  x.dataset.ans=v;var ok=v===x.dataset.ok;fb.className='crs-fb '+(ok?'ok':'no');
  fb.textContent=(ok?t('Correct. '):t('Not quite. The answer is: {x}. ',{x:x.querySelectorAll('label')[+x.dataset.ok].textContent.trim()}))+why;score()})});
 var r=document.createElement('button');r.type='button';r.className='crs-btn';r.textContent=t('Try this quiz again');
 r.addEventListener('click',function(){fs.forEach(function(x){delete x.dataset.ans;x.querySelectorAll('input').forEach(function(i){i.checked=false});var fb=x.querySelector('.crs-fb');fb.textContent='';fb.className='crs-fb'});sc.textContent=''});f.appendChild(r)});
root.querySelectorAll('.crs-fc').forEach(function(w){function pack(el){var rich=!!(el&&el.querySelector&&el.querySelector('svg'));var text=(el.textContent||'').replace(/\s+/g,' ').trim();return {rich:rich,body:rich?el.innerHTML:text,text:text}}
 var items=[].map.call(w.querySelectorAll('li'),function(li){return[pack(li.querySelector('.crs-fc-f')),pack(li.querySelector('.crs-fc-b'))]});
 var i=0,back=false,list=w.querySelector('.crs-fc-list');list.hidden=true;
 var card=document.createElement('button');card.type='button';card.className='crs-fc-one';card.setAttribute('aria-live','polite');
 var bar=document.createElement('div');bar.className='crs-fc-bar';
 function b(t,fn){var x=document.createElement('button');x.type='button';x.className='crs-btn';x.textContent=t;x.addEventListener('click',fn);bar.appendChild(x);return x}
 var pos=document.createElement('span');
 function show(){var face=items[i][back?1:0];if(face.rich)card.innerHTML=face.body;else card.textContent=face.body;card.classList.toggle('back',back);card.setAttribute('aria-label',(back?t('Answer: '):t('Card {i} of {n}: ',{i:i+1,n:items.length}))+face.text+t('. Activate to flip.'));pos.textContent=(i+1)+' / '+items.length}
 card.addEventListener('click',function(){back=!back;show()});
 b(t('Previous'),function(){i=(i-1+items.length)%items.length;back=false;show()});b(t('Flip'),function(){back=!back;show()});b(t('Next'),function(){i=(i+1)%items.length;back=false;show()});
 b(t('Shuffle'),function(){for(var k=items.length-1;k>0;k--){var j=Math.floor(Math.random()*(k+1)),t=items[k];items[k]=items[j];items[j]=t}i=0;back=false;show()});
 var all=b(t('Show all'),function(){list.hidden=!list.hidden;all.setAttribute('aria-pressed',String(!list.hidden))});all.setAttribute('aria-pressed','false');
 bar.appendChild(pos);w.insertBefore(card,list);w.insertBefore(bar,list);show()});
var rs=root.querySelector('[data-reset]');if(rs)rs.addEventListener('click',function(){if(!confirm(t('Clear your saved progress and quiz scores for this course?')))return;S={done:{},quiz:{}};boxes.forEach(function(b){b.checked=false});save()});
var pr=root.querySelector('[data-print]');if(pr)pr.addEventListener('click',function(){window.print()});
var ocw=root.querySelector('.crs-ocw');
if(ocw){var links=[].slice.call(ocw.querySelectorAll('a'));
 function mark(){var h=location.hash;links.forEach(function(a){var on=h?a.getAttribute('href')===h:a.getAttribute('href')==='#syllabus';a.setAttribute('aria-current',on?'page':'false')})}
 links.forEach(function(a){a.addEventListener('click',function(){links.forEach(function(x){x.setAttribute('aria-current','false')});a.setAttribute('aria-current','page')})});
 window.addEventListener('hashchange',mark);mark()}
var opened=[];window.addEventListener('beforeprint',function(){root.querySelectorAll('details:not([open])').forEach(function(d){d.open=true;opened.push(d)})});
window.addEventListener('afterprint',function(){opened.forEach(function(d){d.open=false});opened=[]});prog();
if(/^(aero101|prop|calc1|phys110|chem110|calc2|calc3|cad101)$/.test(root.getAttribute('data-course')||'')){
  var crsPhone=window.matchMedia?window.matchMedia('(max-width:767px)'):null;
  function crsPlaceTops(){
    /* Dec 8: phones skip the work. mobile-fix.css hides every .sp-fold/.sp-hub back-to-top link below 768px, so
       measuring and toggling them only cost style and layout passes during load (Lighthouse mobile). */
    if(crsPhone&&crsPhone.matches)return;
    /* Other courses: a link must start more than 2 viewport heights down.
       AERO 101 (PR #514): more than 3 * window.innerHeight, and .is-past so the
       page can keep those links hidden on first paint and without JavaScript. */
    var aero=root.getAttribute('data-course')==='aero101';
    var vh=Math.max(window.innerHeight||0,document.documentElement.clientHeight||0);
    var limit=aero?3*(window.innerHeight||0):2*vh;
    /* Dec 7: one layout read for all links (was one forced layout per link, slow on the long Template+ pages).
       Show every link, read every position once, then walk top to bottom: a hidden link moves the later
       ones up by at most its own height plus margins, so subtracting that keeps the threshold safe. */
    var ps=[].slice.call(root.querySelectorAll('p.sol-top'));
    ps.forEach(function(p){p.setAttribute('data-top-ok','');p.hidden=false;if(aero)p.classList.add('is-past')});
    var sy=window.scrollY||window.pageYOffset||0;
    var m=ps.map(function(p){var a=p.querySelector('a')||p,cs=getComputedStyle(p);
      return{y:a.getBoundingClientRect().top+sy,h:p.offsetHeight+(parseFloat(cs.marginTop)||0)+(parseFloat(cs.marginBottom)||0)}});
    var shift=0;
    ps.forEach(function(p,i){
      var y=m[i].y-shift;
      var ok=aero?((window.innerHeight||0)>0&&y>=limit):(vh>0&&y>limit);
      if(!ok)shift+=m[i].h;
      p.hidden=!ok;
      if(ok)p.setAttribute('data-top-ok','');else p.removeAttribute('data-top-ok');
      if(aero)p.classList.toggle('is-past',ok);
    });
  }
  var crsTopT;
  function crsPlaceTopsSoon(){if(crsTopT)cancelAnimationFrame(crsTopT);crsTopT=requestAnimationFrame(crsPlaceTops)}
  window.addEventListener('resize',crsPlaceTopsSoon);
  root.querySelectorAll('details').forEach(function(d){d.addEventListener('toggle',crsPlaceTopsSoon)});
  if(typeof ResizeObserver==='function'){try{new ResizeObserver(crsPlaceTopsSoon).observe(root)}catch(e){}}
  crsPlaceTops();
}
})();
/* Keep the course Download menu, which uses the nav dropdown rules, inside the
   screen on a phone. Shift it only when it would paint past the viewport. */
(function(){
  var pop=document.getElementById("aero-dl"),btn=document.getElementById("aero-dl-btn");
  if(!pop||!btn)return;
  function viewW(){
    var a=window.innerWidth||0,b=document.documentElement.clientWidth||0;
    var v=window.visualViewport&&window.visualViewport.width||0,n=[];
    if(a)n.push(a);if(b)n.push(b);if(v)n.push(v);
    return Math.min.apply(null,n);
  }
  function place(){
    if(pop.hidden){pop.style.transform="";return}
    pop.style.transform="";
    var r=pop.getBoundingClientRect(),m=12,vw=viewW(),dx=0;
    if(r.left<m)dx=m-r.left;
    if(r.right+dx>vw-m)dx+=(vw-m)-(r.right+dx);
    if(r.left+dx<m)dx=m-r.left;
    if(dx)pop.style.transform="translateX("+dx+"px)";
  }
  new MutationObserver(place).observe(pop,{attributes:true,attributeFilter:["hidden"]});
  window.addEventListener("resize",place);
  btn.addEventListener("click",function(){requestAnimationFrame(place)});
})();
/* Footnote back-links and "Back to text" (Dec 10, Bryan). Superscripts and back-links are plain #hash links, so they work without JS.
   With JS: (1) a click on a superscript remembers which one it was (the current history entry is stamped with its #ref id, then the
   jump to Sources pushes a new entry, so the browser Back button and an iPad swipe return to it); (2) the Sources entry it lands on
   shows a visible "Back to text" link to that exact superscript; (3) any back-link opens the closed sections that hold the citation
   (outermost first), scrolls it into view below the sticky header (scroll-margin-top in CSS) and flashes it briefly. */
(function(){
  var L=(document.documentElement.lang||'en').slice(0,2),
      TXT={en:'Back to text',fr:'Retour au texte',es:'Volver al texto',ar:'العودة إلى النص',he:'חזרה לטקסט',it:'Torna al testo'}[L]||'Back to text';
  function jump(t){try{t.scrollIntoView({behavior:'auto',block:'start'})}catch(e){t.scrollIntoView()}}
  function settle(t){jump(t);requestAnimationFrame(function(){jump(t)});setTimeout(function(){jump(t)},250);setTimeout(function(){jump(t)},700);setTimeout(function(){jump(t)},1300)}
  function flash(t){t.classList.remove('crs-flash');void t.offsetWidth;t.classList.add('crs-flash');setTimeout(function(){t.classList.remove('crs-flash')},2200)}
  function open(id,after){var t=id&&document.getElementById(id);if(!t)return;var ds=[],closed=false;for(var d=t.closest('details');d;d=d.parentElement&&d.parentElement.closest('details'))ds.push(d);
    for(var i=ds.length-1;i>=0;i--)if(!ds[i].open){ds[i].open=true;closed=true}
    if(after||closed){settle(t);if(/^ref-/.test(id))flash(t)}}
  var last=null;
  try{last=sessionStorage.getItem('crs-lastcite')}catch(e){}
  function clearReturn(){document.querySelectorAll('.crs-return').forEach(function(x){x.remove()});document.querySelectorAll('.crs-back.is-return').forEach(function(x){x.classList.remove('is-return')})}
  function showReturn(){
    clearReturn();
    var m=/^#(src-[\w-]+)$/.exec(location.hash);if(!m)return;
    var li=document.getElementById(m[1]),c=document.getElementById(last);
    if(!li)return;
    settle(li); /* long smooth jumps overshoot while the sections they pass render, so settle on the entry */
    if(!c||c.getAttribute('href')!=='#'+m[1])return;
    var r=document.createElement('a');r.className='crs-return';r.href='#'+last;
    var ar=document.createElement('span');ar.setAttribute('aria-hidden','true');ar.textContent='\u21a9';
    r.appendChild(ar);r.appendChild(document.createTextNode(' '+TXT));li.appendChild(r);
    var b=li.querySelector('.crs-back[href="#'+last+'"]');if(b)b.classList.add('is-return');
  }
  document.addEventListener('click',function(e){
    var c=e.target.closest&&e.target.closest('.crs-cite a[href^="#src-"]');
    if(c&&c.id){last=c.id;try{sessionStorage.setItem('crs-lastcite',last)}catch(x){}
      try{history.replaceState(history.state,'','#'+c.id)}catch(x){}return}
    var a=e.target.closest&&e.target.closest('a[role="doc-backlink"],a.crs-return');
    if(a)open((a.getAttribute('href')||'').slice(1),true)});
  window.addEventListener('hashchange',function(){open(location.hash.slice(1),/^#ref-/.test(location.hash));showReturn()});
  if(/^#ref-/.test(location.hash))open(location.hash.slice(1),true);
  showReturn();
})();
/* Dec 8 (Lighthouse mobile): pre-rendered KaTeX inside closed sections waits in <template class="crs-kx"> and is put in place
   the moment its section opens (summary click, any script that opens it, a #hash jump), and for print. The plain-text line
   under each formula (p.crs-eqtext) is always in the page. */
/* Dec 13: on pages with <meta name="crs-kx"> the formulas live in one shared JSON file (scripts/kx_external.py); each
   template holds only its index (data-kx). The file is fetched after load, or at once when a section opens first. */
(function(){
  if(!document.querySelector('template.crs-kx'))return;
  var meta=document.querySelector('meta[name="crs-kx"]'),src=meta&&meta.getAttribute('content'),data=null,wait=[],asked=false;
  function load(cb){if(data){cb();return}wait.push(cb);if(asked)return;asked=true;
    fetch(src).then(function(r){return r.json()}).then(function(d){data=d;wait.splice(0).forEach(function(f){f()})}).catch(function(){asked=false})}
  function put(t){if(t.parentNode)t.parentNode.replaceChild(document.importNode(t.content,true),t)}
  function fill(t){var k=t.getAttribute('data-kx');
    if(k===null||!src){put(t);return}
    load(function(){if(!t.parentNode||data[+k]==null)return;t.innerHTML=data[+k];put(t)})}
  function fillIn(el){if(el&&el.querySelectorAll)[].forEach.call(el.querySelectorAll('template.crs-kx'),fill)}
  function all(){fillIn(document)}
  document.addEventListener('click',function(e){var s=e.target&&e.target.closest&&e.target.closest('summary');if(s)fillIn(s.parentElement)},true);
  document.addEventListener('toggle',function(e){if(e.target&&e.target.open)fillIn(e.target)},true);
  window.addEventListener('beforeprint',all);
  if(window.matchMedia){var mq=window.matchMedia('print'),f=function(e){if(e.matches)all()};if(mq.addEventListener)mq.addEventListener('change',f);else if(mq.addListener)mq.addListener(f)}
  [].forEach.call(document.querySelectorAll('template.crs-kx'),function(t){if(!t.closest('details:not([open])'))fill(t)});
  if(src){var pre=function(){setTimeout(function(){load(function(){})},1500)};if(document.readyState==='complete')pre();else window.addEventListener('load',pre)}
})();
