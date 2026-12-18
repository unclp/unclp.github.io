'use strict';
(()=>{
 const controls=document.getElementById('catalog');
 if(!controls)return;
 const q=controls.querySelector('input'),lang=controls.querySelector('select');
 const list=controls.querySelector('ul'),status=controls.querySelector('output');
 const rows=[...document.querySelectorAll('#material .publication')].map(box=>{
  const title=box.querySelector('strong[lang]');
  const anchor=box.closest('li[id],details[id]');
  return {title:title.textContent,lang:title.lang,id:anchor.id};
 });
 const norm=s=>s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/ß/g,'ss').trim();
 function filter(){
  const term=norm(q.value);
  list.replaceChildren();
  status.textContent='';
  if(!term&&!lang.value)return;
  for(const item of rows){
   if(lang.value&&item.lang!==lang.value)continue;
   if(!norm(item.title).includes(term))continue;
   const li=document.createElement('li'),a=document.createElement('a');
   a.lang=item.lang;a.href='#'+item.id;a.textContent=item.title+' · '+item.lang.toUpperCase();
   li.append(a);list.append(li);
  }
  status.textContent=list.children.length?status.dataset.matches+' · '+list.children.length:status.dataset.empty;
 }
 q.addEventListener('input',filter);lang.addEventListener('change',filter);
 controls.querySelector('button').onclick=()=>{q.value='';lang.value='';filter();q.focus()};
 filter();
})();