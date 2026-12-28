/* French Space page mission explorer. Uses only the existing dated Horizons snapshot. */
(function () {
  'use strict';
  var root=document.getElementById('space-voyages-app');
  var section=document.getElementById('voyages');
  var payload=document.getElementById('space-voyages-content');
  if(!root||!section||!payload)return;
  var content;
  try{content=JSON.parse(payload.textContent);}catch(e){return;}
  if(!Array.isArray(content.missions)||!content.missions.length)return;
  var card=root.querySelector('#sv-card'), tabs=root.querySelector('#sv-missions');
  var groups=Array.from(root.querySelectorAll('[data-voy-group]'));
  var missions=content.missions;
  var group='oceans', selected=null, started=false, ranges=null, rangeState='idle';
  var observer;
  function node(tag,text,cls){
    var n=document.createElement(tag);
    if(text!=null)n.textContent=text;
    if(cls)n.className=cls;
    return n;
  }
  function byId(id){return missions.find(function(m){return m.id===id;});}
  function missionFromHash(){
    var h=location.hash.slice(1);
    return h.indexOf('voyage-')===0?byId(h.slice(7)):null;
  }
  function validRange(n){return typeof n==='number'&&Number.isFinite(n)&&n>=0;}
  function km(n){
    if(n<1000000)return Math.round(n).toLocaleString('fr-FR')+' km';
    if(n>=1000000000)return (n/1000000000).toLocaleString('fr-FR',{maximumFractionDigits:2})+' milliards de km';
    return (n/1000000).toLocaleString('fr-FR',{maximumFractionDigits:n>=100000000?1:2})+' millions de km';
  }
  function updateHash(m){
    if(history.replaceState)history.replaceState(null,'','#voyage-'+m.id);
  }
  function ratio(n){
    var v=n/384400;
    return v.toLocaleString('fr-FR',{maximumFractionDigits:v<100?1:0});
  }
  function addStat(box,label,value){
    var stat=node('div',null,'sv-stat');
    stat.append(node('dt',label),node('dd',value));box.append(stat);
  }
  function distancePanel(m){
    var box=node('div',null,'sv-range');
    box.append(node('h4','À quelle distance de chez nous ?'));
    if(rangeState==='loading'){box.append(node('p','Chargement des distances datées…'));return box;}
    var row=ranges&&ranges.missions&&ranges.missions[m.id];
    if(!row||!row.ok||!validRange(row.earthKm)||typeof row.asOf!=='string'||!/^\d{4}-\d{2}-\d{2}T/.test(row.asOf)){
      box.append(node('p','Aucune estimation de distance vérifiée n’est actuellement disponible pour cette mission.'));
      return box;
    }
    box.append(node('p','Estimation NASA/JPL Horizons · '+row.asOf.slice(0,10)+' UTC','sv-date'));
    var stats=node('dl',null,'sv-stats');
    addStat(stats,'Distance depuis la Terre',km(row.earthKm));
    if(validRange(row.destKm)&&typeof row.destName==='string'&&row.destName) addStat(stats,'Distance depuis '+({Earth:'la Terre',Jupiter:'Jupiter',Europa:'Europe',Ganymede:'Ganymède',Mercury:'Mercure',Sun:'le Soleil',Didymos:'Didymos',Psyche:'Psyché'}[row.destName]||row.destName),km(row.destKm));
    addStat(stats,'Comparaison avec la distance Terre–Lune','Environ '+ratio(row.earthKm)+'×');
    box.append(stats);
    box.append(node('p','Une distance Terre–Lune = 384 400 km. On compare des distances, et non la durée ou la longueur du trajet.','sv-note small'));
    return box;
  }
  function render(m){
    if(!m)return;
    card.replaceChildren();
    var header=node('div',null,'sv-card-head');
    header.append(node('p',m.name,'sv-mission-name'),node('h3',m.question));
    card.append(header);
    var layout=node('div',null,'sv-layout'), side=node('div',null,'sv-visual');
    var images=Array.isArray(m.images)?m.images:[];
    if(images.length){
      var gallery=node('div',null,'sv-gallery');
      images.forEach(function(x){
        if(typeof x.src!=='string'||!/^assets\//.test(x.src))return;
        var img=node('img');img.src='../'+x.src;img.alt=x.alt||'';img.loading='lazy';img.decoding='async';gallery.append(img);
      });
      side.append(gallery);
    }
    side.append(node('p',m.target,'sv-target'),node('p',m.credit,'sv-credit'));
    var detail=node('div',null,'sv-detail');
    detail.append(node('h4','Que cherchons-nous à apprendre ?'),node('p',m.what),node('h4','Pourquoi est-ce important ?'),node('p',m.why),distancePanel(m));
    var source=node('a','Découvrir la mission officielle','sv-source');
    if(typeof m.official==='string'&&/^https:\/\/(science\.nasa\.gov|www\.esa\.int)\//.test(m.official)){source.href=m.official;source.rel='noopener';source.target='_blank';detail.append(source);}
    layout.append(side,detail);card.append(layout);
  }
  function choose(m,changeHash){
    if(!m)return;
    selected=m;
    if(changeHash)updateHash(m);
    Array.from(tabs.querySelectorAll('button')).forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.svId===m.id));});
    render(m);
  }
  function setGroup(id,preferred,changeHash){
    group=id;
    groups.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.voyGroup===id));});
    var available=missions.filter(function(m){return group==='all'||m.group===group;});
    tabs.replaceChildren();
    available.forEach(function(m){
      var b=node('button',m.name);b.type='button';b.dataset.svId=m.id;b.setAttribute('aria-pressed','false');
      b.addEventListener('click',function(){choose(m,true);});tabs.append(b);
    });
    choose(available.find(function(m){return preferred&&m.id===preferred.id;})||available[0],changeHash);
  }
  function start(){
    if(started)return;
    started=true;if(observer)observer.disconnect();
    rangeState='loading';
    var desired=missionFromHash();
    setGroup(desired?desired.group:group,desired,false);
    var ctrl=typeof AbortController!=='undefined'?new AbortController():null;
    var timeout=ctrl?setTimeout(function(){ctrl.abort();},12000):null;
    fetch(root.dataset.range,{credentials:'omit',signal:ctrl?ctrl.signal:undefined}).then(function(r){if(!r.ok)throw Error('range snapshot unavailable');return r.json();}).then(function(j){ranges=j;rangeState='ready';}).catch(function(){rangeState='unavailable';}).finally(function(){if(timeout)clearTimeout(timeout);if(selected)render(selected);});
  }
  groups.forEach(function(b){b.addEventListener('click',function(){start();setGroup(b.dataset.voyGroup,selected,true);});});
  window.addEventListener('hashchange',function(){var desired=missionFromHash();if(desired){start();setGroup(desired.group,desired,false);}else if(location.hash==='#voyages')start();});
  if(missionFromHash()||location.hash==='#voyages')start();
  else if('IntersectionObserver' in window){observer=new IntersectionObserver(function(entries){if(entries.some(function(e){return e.isIntersecting;}))start();},{rootMargin:'160px'});observer.observe(section);}
  else start();
})();
