(() => {
  const route = document.querySelector('#consulting .route');
  if (!route) return;
  const labels = [...route.querySelectorAll('li')];
  const info = route.querySelector('.route-info');
  const notes = [...info.children];
  const layer = route.querySelector('.route-points');
  if (labels.length !== 6 || notes.length !== 6 || !layer) return;
  const icons = [
    '<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6M7 11l2-2 2 2 2-3"/>',
    '<path d="M12 3v18M6 21h12M3 7l9-2 9 2M5 7l-4 9h8ZM19 7l-4 9h8Z"/>',
    '<path d="m3 7 9-5 9 5-9 5ZM3 12l9 5 9-5M3 17l9 5 9-5"/>',
    '<path d="M1 9l11-6 11 6-11 6ZM5 12v5q7 6 14 0v-5M22 10v7"/>',
    '<path d="M3 7h6m4 0h8M3 17h10m4 0h4"/><circle cx="10" cy="7" r="3"/><circle cx="15" cy="17" r="3"/>',
    '<circle cx="12" cy="12" r="10"/><path d="m7 12 3.5 3.5L17 9"/>'
  ];
  const svg = document.createElementNS('http://www.w3.org/2000/svg','svg');
  svg.setAttribute('aria-hidden','true');
  svg.classList.add('trail');
  layer.append(svg);
  const links = icons.slice(1).map(() => svg.appendChild(document.createElementNS(svg.namespaceURI,'path')));
  const buttons = labels.map((li,i) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.setAttribute('aria-controls',info.id);
    button.innerHTML = '<span><svg aria-hidden="true" viewBox="0 0 24 24">'+icons[i]+'</svg></span>';
    button.append(li.textContent);
    button.addEventListener('click', () => {
      select(i);
      const url = new URL(location.href);
      url.searchParams.set('step',String(i+1));
      url.hash = 'consulting';
      try {history.replaceState(history.state,'',url)} catch {}
    });
    layer.append(button);
    return button;
  });
  function select(index) {
    buttons.forEach((button,i) => {
      button.setAttribute('aria-pressed',String(i === index));
      notes[i].hidden = i !== index;
    });
    links.forEach((path,i) => path.classList.toggle('covered', i < index));
  }
  function draw() {
    const box = layer.getBoundingClientRect();
    const points = buttons.map(button => {
      const r = button.firstElementChild.getBoundingClientRect();
      return [r.left-box.left+r.width/2,r.top-box.top+r.height/2];
    });
    // Trace the silver switchbacks in the original 16:9 image on wider cards.
    if (box.width >= 400 && box.height <= box.width * .79) {
      const w = box.width / 707, h = box.width * 9 / 16 / 397;
      const [a,b,c,d,e,f] = points.map(([x,y]) => [x/w,y/h].join(' '));
      const segments = [
        'M'+a+' C299 324 388 316 '+b,
        'M'+b+' C558 249 534 245 '+c,
        'M'+c+' C316 186 444 189 '+d,
        'M'+d+' C604 143 714 148 '+e,
        'M'+e+' C546 95 677 106 '+f
      ];
      links.forEach((path,i) => {
        path.setAttribute('transform','scale('+w+' '+h+')');
        path.setAttribute('d',segments[i]);
      });
      return;
    }
    links.forEach((path,i) => {
      path.removeAttribute('transform');
      const [x,y] = points[i], [u,v] = points[i+1], mid = (y+v)/2;
      path.setAttribute('d', 'M'+x+' '+y+' C'+x+' '+mid+' '+u+' '+mid+' '+u+' '+v);
    });
  }
  route.querySelector('ol').hidden = true;
  route.classList.add('interactive');
  const step = new URLSearchParams(location.search).get('step');
  select(/^[1-6]$/.test(step) ? Number(step)-1 : 0);
  info.setAttribute('aria-live','polite');
  const observer = new ResizeObserver(draw);
  observer.observe(layer);
  buttons.forEach(b => observer.observe(b));
  draw();
})();