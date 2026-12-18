(() => {
 const dialog=document.querySelector('#credential');
 if(!dialog?.showModal)return;
 const image=dialog.querySelector('img'), zoom=dialog.querySelector('input'), paper=image.parentElement;
 let trigger;
 const resize=()=>{image.width=Math.round(paper.clientWidth*Number(zoom.value))};
 zoom.oninput=resize;
 window.addEventListener('resize',()=>{if(dialog.open)resize()});
 dialog.querySelector('button').onclick=()=>dialog.close();
 for(const link of document.querySelectorAll('#portfolio a[data-enlarge]')){
   link.addEventListener('click',event=>{
     if(event.button||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
     event.preventDefault();
     trigger=link;
     image.src=link.href;
     image.alt=link.textContent;
     dialog.querySelector('h3').textContent=link.textContent;
     dialog.querySelector('a').href=link.href;
     zoom.value=1;
     dialog.showModal();
     resize();
     paper.scrollTo(0,0);
   });
 }
 dialog.onclose=()=>{image.removeAttribute('src');trigger?.focus({preventScroll:true})};
})();