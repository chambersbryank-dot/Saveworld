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
    /* Back to top never shows in the first two screens: each link must start more than
       2 viewport heights below the top of the page. Links are placed top to bottom so that
       hiding one cannot pull a later one back into the first two screens. */
    var vh=Math.max(window.innerHeight||0,document.documentElement.clientHeight||0);
    var limit=2*vh;
    /* Dec 7: one layout read for all links (was one forced layout per link, slow on the long Template+ pages).
       Show every link, read every position once, then walk top to bottom: a hidden link moves the later
       ones up by at most its own height plus margins, so subtracting that keeps the two-screen rule safe. */
    var ps=[].slice.call(root.querySelectorAll('p.sol-top'));
    ps.forEach(function(p){p.setAttribute('data-top-ok','');p.hidden=false});
    var sy=window.scrollY||window.pageYOffset||0;
    var m=ps.map(function(p){var a=p.querySelector('a')||p,cs=getComputedStyle(p);
      return{y:a.getBoundingClientRect().top+sy,h:p.offsetHeight+(parseFloat(cs.marginTop)||0)+(parseFloat(cs.marginBottom)||0)}});
    var shift=0;
    ps.forEach(function(p,i){
      var ok=vh>0&&(m[i].y-shift)>limit;
      if(!ok)shift+=m[i].h;
      p.hidden=!ok;
      if(ok)p.setAttribute('data-top-ok','');else p.removeAttribute('data-top-ok');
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
/* Footnote back-links: open the closed section that holds the citation before the browser scrolls to it. */
(function(){
  function open(id){var t=id&&document.getElementById(id);if(!t)return;for(var d=t.closest('details');d;d=d.parentElement&&d.parentElement.closest('details')){if(!d.open)d.open=true}}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[role="doc-backlink"]');if(a)open((a.getAttribute('href')||'').slice(1))});
  window.addEventListener('hashchange',function(){open(location.hash.slice(1))});
  if(/^#ref-/.test(location.hash))open(location.hash.slice(1));
})();
/* Dec 8 (Lighthouse mobile): pre-rendered KaTeX inside closed sections waits in <template class="crs-kx"> and is put in place
   the moment its section opens (summary click, any script that opens it, a #hash jump), and for print. The plain-text line
   under each formula (p.crs-eqtext) is always in the page. */
(function(){
  if(!document.querySelector('template.crs-kx'))return;
  function fill(t){if(t.parentNode)t.parentNode.replaceChild(document.importNode(t.content,true),t)}
  function fillIn(el){if(el&&el.querySelectorAll)[].forEach.call(el.querySelectorAll('template.crs-kx'),fill)}
  function all(){fillIn(document)}
  document.addEventListener('click',function(e){var s=e.target&&e.target.closest&&e.target.closest('summary');if(s)fillIn(s.parentElement)},true);
  document.addEventListener('toggle',function(e){if(e.target&&e.target.open)fillIn(e.target)},true);
  window.addEventListener('beforeprint',all);
  if(window.matchMedia){var mq=window.matchMedia('print'),f=function(e){if(e.matches)all()};if(mq.addEventListener)mq.addEventListener('change',f);else if(mq.addListener)mq.addListener(f)}
  [].forEach.call(document.querySelectorAll('template.crs-kx'),function(t){if(!t.closest('details:not([open])'))fill(t)});
})();
