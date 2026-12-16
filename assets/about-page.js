/* About-only: Back to top never appears in the first two screens. */
(function(){
  var root=document.body;
  if(!root||!root.classList.contains('about-page')) return;
  function placeTops(){
    var vh=Math.max(window.innerHeight||0,document.documentElement.clientHeight||0);
    var limit=2*vh;
    /* Measure top to bottom. Show briefly so a hidden link is not measured at y=0. */
    root.querySelectorAll('p.sol-top').forEach(function(p){
      p.setAttribute('data-top-ok','');
      p.removeAttribute('hidden');
      var a=p.querySelector('a')||p;
      var y=a.getBoundingClientRect().top+(window.scrollY||window.pageYOffset||0);
      var ok=vh>0&&y>limit;
      if(ok)p.setAttribute('data-top-ok','');
      else p.removeAttribute('data-top-ok');
    });
  }
  var t;
  function soon(){if(t)cancelAnimationFrame(t);t=requestAnimationFrame(placeTops)}
  window.addEventListener('resize',soon);
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',soon);
  else soon();
  window.addEventListener('load',soon);
})();
