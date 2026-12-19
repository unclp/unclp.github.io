(() => {
  const route = document.querySelector('#consulting .route');
  if (!route) return;
  const labels = [...route.querySelectorAll('li')];
  const notes = [...route.querySelectorAll('.route-info > div')];
  const layer = route.querySelector('.route-points');
  if (labels.length !== 6 || notes.length !== 6) return;
  const buttons = [];
  function select(index) {
    buttons.forEach((pair, i) => {
      for (const button of pair) button.setAttribute('aria-pressed', String(i === index));
      notes[i].hidden = i !== index;
    });
  }
  labels.forEach((li, i) => {
    const label = li.textContent;
    const point = document.createElement('button');
    point.type = 'button';
    point.setAttribute('aria-label', (i+1) + '. ' + label);
    point.setAttribute('aria-controls', 'route-info');
    point.textContent = i+1;
    const name = point.cloneNode(false);
    name.removeAttribute('aria-label');
    name.textContent = label;
    point.onclick = name.onclick = () => {
      select(i);
      const url = new URL(location.href);
      url.searchParams.set('step', String(i+1));
      url.hash = 'consulting';
      try { history.replaceState(history.state, '', url); } catch {}
    };
    layer.append(point);
    li.replaceChildren(name);
    buttons.push([point, name]);
  });
  const step = new URLSearchParams(location.search).get('step');
  select(/^[1-6]$/.test(step) ? Number(step)-1 : 0);
  route.classList.add('interactive');
  route.querySelector('.route-info').setAttribute('aria-live', 'polite');
})();