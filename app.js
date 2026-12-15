'use strict';
history.scrollRestoration='manual';
const $ = selector => document.querySelector(selector);
const root = document.documentElement;
const drawer = $('#drawer');
const theme = $('#theme');
const motion = $('#motion');

$('#menu').onclick = () => drawer.showModal();
drawer.onclick = e => {
  if (e.target.closest('button,a') || e.target === drawer) drawer.close();
};
function markSection() {
  const target = document.getElementById(location.hash.slice(1));
  const current = target?.closest('[data-nav]')?.dataset.nav || 'oekosystem';
  for (const a of document.querySelectorAll('header a')) {
    if (a.hash === '#' + current) a.setAttribute('aria-current', 'location');
    else a.removeAttribute('aria-current');
  }
  if (!target) return;
  for(let parent=target; parent; parent=parent.parentElement) {
    if(parent.matches('details')) parent.open=true;
  }
  const focus=target.matches('details') ? target.querySelector('summary') : target;
  if (!focus.matches('summary,a,button')) focus.tabIndex=-1;
  focus.focus({preventScroll:true});
  target.scrollIntoView({block:'start'});
}
document.addEventListener('click',e=>{
  const link=e.target.closest('a[href^="#"]');
  if(link && link.hash===location.hash) markSection();
});
for (const media of document.querySelectorAll('audio,video')) {
  media.closest('details').addEventListener('toggle', e=>{
    if (!e.currentTarget.open) media.pause();
  });
  media.addEventListener('play',()=>{
    for(const other of document.querySelectorAll('audio,video')) if(other!==media) other.pause();
  });
}
addEventListener('hashchange', markSection);
markSection();
function syncTheme() {
  $('meta[name="color-scheme"]').content = 'only ' + root.dataset.theme;
  theme.setAttribute('aria-pressed', root.dataset.theme === 'dark');
}
syncTheme();
addEventListener('pageshow', event=>{
  if(event.persisted){ root.dataset.theme='light'; syncTheme(); }
  if(location.hash) {
    markSection();
    requestAnimationFrame(markSection);
  }
});
theme.onclick = () => {
  root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
  syncTheme();

};

const preference = matchMedia('(prefers-reduced-motion: reduce)');
const wordmark = createWordmark($('.brand'), {logo:document.body.dataset.logo, logoDelayMs:Number(document.body.dataset.delay)});
let paused = preference.matches;
const hero = $('.hero');
function syncMotion() {
  const rect=hero.getBoundingClientRect();
  const visible=rect.bottom>0 && rect.top<innerHeight;
  root.classList.toggle('running', visible && !document.hidden && !paused);
  wordmark.sync(root.classList.contains('running'), preference.matches);
  motion.textContent = paused ? '▶' : 'Ⅱ';
  motion.setAttribute('aria-label', paused ? 'Animation starten' : 'Animation pausieren');
}
motion.onclick = () => { paused = !paused; syncMotion(); };
preference.addEventListener('change', () => { paused = preference.matches; syncMotion(); });
document.addEventListener('visibilitychange', syncMotion);
new IntersectionObserver(syncMotion).observe(hero);
syncMotion();

// Embedded originals exist only in the portable file. Decode on first expansion.
for (const group of document.querySelectorAll('#material details')) {
  function preparePDFs() {
    if (!group.open) return;
    for (const data of group.querySelectorAll('[data-pdf]:not([href])')) {
      if (data.hasAttribute('href')) continue;
      const key = data.dataset.pdf;
      const source = document.getElementById('pdf-' + key);
      const encoded = source.content.textContent;
      const bytes = Uint8Array.fromBase64 ? Uint8Array.fromBase64(encoded)
        : Uint8Array.from(atob(encoded), c => c.charCodeAt(0));
      const url = URL.createObjectURL(new Blob([bytes], {type:'application/pdf'}));
      group.querySelectorAll('[data-pdf="' + key + '"]').forEach(a => a.href = url);
      source.remove();
    }
    group.removeEventListener('toggle', preparePDFs);
  }
  group.addEventListener('toggle', preparePDFs);
  preparePDFs();
}
