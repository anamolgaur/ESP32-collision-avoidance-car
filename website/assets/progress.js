fetch('/data/timeline.json').then(r=>r.json()).then(d=>{
  document.getElementById('status').textContent=d.status;
  const ol=document.getElementById('steps');
  d.steps.forEach(s=>{const li=document.createElement('li');li.className=s.state;
    if(s.date){const t=document.createElement('time');t.dateTime=s.date;t.textContent=new Date(s.date+'T00:00').toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'});li.append(t)}
    const b=document.createElement('b');b.textContent=s.title;li.append(b);
    const p=document.createElement('p');p.textContent=s.text;li.append(p);
    if(s.image){const i=document.createElement('img');i.src=s.image;i.alt=s.alt||'';i.loading='lazy';li.append(i)}
    ol.append(li)})});
document.querySelectorAll('.codebox').forEach(b=>0);
