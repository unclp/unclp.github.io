'use strict';

// A single drum between "uncl" and ".ai". Only adjacent faces need rendering.
function createWordmark(svg, data) {
  const mark = svg.querySelector('#mark');
  const suffix = svg.querySelector('#suffix');
  const faces = ['pi', 'three', 'comma', 'one', 'four', 'latin-p'];
  const paths = {
    three: 'M213 21C216 10 225 6 237 6C252 6 261 14 261 25Q261 35 252 40C270 47 264 76 237 76Q216 76 211 59L224 54Q227 64 237 64C253 64 253 46 237 46H229V34H237C251 34 251 18 237 18Q228 18 226 26Z',
    comma: 'M226 67Q238 63 237 55C221 56 222 33 236 33C254 33 249 70 228 75Z',
    one: 'M215 24L233 7H244V63H257V75H216V63H230V26L223 33Z',
    four: 'M241 7H255V48H264V60H255V75H241V60H210V48ZM241 26L225 48H241Z'
  };
  const ns = svg.namespaceURI;
  const defs = svg.querySelector('defs');
  const moving = data.logo === 'wechsel';
  // Time for each step, including a short readable stop before the next turn.
  const steps = [[320,170],[255,125],[245,160],[285,235],[475,0]];
  const duration = steps.reduce((sum,[roll,hold])=>sum+roll+hold,0);
  let drum, panels;
  function setGlyph(node, id) {
    node.querySelectorAll('use').forEach(part=>part.setAttribute('href','#'+id));
  }
  function prepare() {
    for(const [id,d] of Object.entries(paths)){
      const path=document.createElementNS(ns,'path');
      path.id=id;
      path.setAttribute('d',d);
      path.setAttribute('fill-rule','evenodd');
      defs.append(path);
    }
    const clip=document.createElementNS(ns,'clipPath');
    clip.id='reel-window';
    const windowPath=document.createElementNS(ns,'path');
    windowPath.setAttribute('d','M200 0H289V84H200Z');
    clip.append(windowPath);
    defs.append(clip);
    drum=document.createElementNS(ns,'g');
    drum.setAttribute('clip-path','url(#reel-window)');
    panels=faces.map(id=>{
      const panel=mark.cloneNode(true);
      panel.removeAttribute('id');
      setGlyph(panel,id);
      panel.setAttribute('display','none');
      drum.append(panel);
      return panel;
    });
    svg.append(drum);
    mark.setAttribute('display','none');
  }
  function finish() {
    setGlyph(mark,'latin-p');
    suffix.setAttribute('transform','translate(-18 0)');
    mark.removeAttribute('display');
    drum?.remove();
    svg.dataset.face='latin-p';
    finished=true;
  }
  function roll(time) {
    if(time>=duration) return finish();
    if(!drum) prepare();
    let i=0;
    while(time>=steps[i][0]+steps[i][1]){
      time-=steps[i][0]+steps[i][1];
      i++;
    }
    const u=Math.min(1,time/steps[i][0]);
    const t=u*u*(3-2*u);
    const position=i+t;
    // Let the wide pi clear the decimal point before spacing the narrower glyphs.
    if(i===0){
      const shift=Math.min(1,Math.max(0,(time-215)/260));
      suffix.setAttribute('transform','translate('+(-18*shift*shift*(3-2*shift))+' 0)');
    } else if(suffix.getAttribute('transform')!=='translate(-18 0)'){
      suffix.setAttribute('transform','translate(-18 0)');
    }
    panels.forEach((panel,index)=>{
      const offset=position-index;
      if(Math.abs(offset)>=1){
        if(!panel.hasAttribute('display')) panel.setAttribute('display','none');
        return;
      }
      panel.removeAttribute('display');
      const angle=offset*Math.PI/2;
      const scale=0.25+0.75*Math.cos(angle);
      const y=42+58*Math.sin(angle);
      const widthScale=1-0.18*Math.sin(angle)**2;
      panel.setAttribute('transform','translate(236 '+y+') scale('+widthScale+' '+scale+') translate(-236 -42)');
      panel.setAttribute('opacity',Math.pow(Math.cos(angle),0.65));
    });
    const current=faces[Math.round(position)];
    if(svg.dataset.face!==current) svg.dataset.face=current;
  }

  let elapsed=0, start=null, timer, frame;
  let finished=!moving;
  svg.dataset.face='pi';
  if(data.logo==='P') finish();
  function tick() {
    const time=elapsed+performance.now()-start-data.logoDelayMs;
    roll(Math.max(0,time));
    if(!finished) frame=requestAnimationFrame(tick);
  }
  return {
    sync(running,reduced) {
      if(finished) return;
      if(start!==null && (!running || reduced)){
        elapsed+=performance.now()-start;
        start=null;
        clearTimeout(timer);
        cancelAnimationFrame(frame);
      }
      if(reduced) finish();
      else if(running && start===null){
        start=performance.now();
        timer=setTimeout(()=>{frame=requestAnimationFrame(tick)},Math.max(0,data.logoDelayMs-elapsed));
      }
    }
  };
}
