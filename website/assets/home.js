(function(){var base=document.currentScript&&document.currentScript.src?'':'';fetch('/data/timeline.json').then(function(r){return r.json()}).then(function(d){
var st=document.getElementById('homestatus');if(st&&d.status)st.textContent=d.status;
var ul=document.getElementById('homelog');if(!ul)return;
var items=d.steps.filter(function(s){return s.date&&s.state!=='next'}).sort(function(a,b){return a.date<b.date?1:-1}).slice(0,5);
if(!items.length)return;ul.textContent='';
items.forEach(function(s){var li=document.createElement('li'),t=document.createElement('time'),sp=document.createElement('span');
t.textContent=new Date(s.date+'T00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'});
sp.textContent=s.title+(s.text?': '+s.text:'');li.append(t,sp);ul.append(li)})}).catch(function(){})})();
