'use strict';
// Match the existing site preference, but make changes on this preview local to the page.
// No storage writes, network calls, cookies, analytics or dependency loads.
(() => {
  const root = document.documentElement;
  function isPhone() {
    const ua = navigator.userAgent;
    const touch = navigator.maxTouchPoints > 0;
    const appleTablet = /iPad/i.test(ua) || (/Macintosh/i.test(ua) && touch);
    if (appleTablet || /Tablet|PlayBook|Kindle|Silk\/|Nexus (7|9|10)\b|SM-T\w+/i.test(ua)) return false;
    if (/iPhone|iPod|Windows Phone/i.test(ua)) return true;
    if (/Android/i.test(ua)) return /\bMobile\b/i.test(ua);
    if (/Windows NT|Macintosh|CrOS|Linux x86_64/i.test(ua)) return false;
    if (navigator.userAgentData?.mobile || /\b(Mobile|Mobi|IEMobile)\b/i.test(ua)) return true;
    return touch && matchMedia('(pointer:coarse)').matches && Math.min(screen.width, screen.height) < 600;
  }
  let saved = null;
  try {
    const value = localStorage.getItem('unclp.theme');
    if (value === 'dark' || value === 'light') saved = value;
  } catch { /* Storage can be unavailable; preview still works. */ }
  root.dataset.theme = saved || (isPhone() ? 'dark' : 'light');
  document.addEventListener('DOMContentLoaded', () => {
    const control = document.getElementById('theme');
    if (!control) return;
    const apply = () => control.setAttribute('aria-pressed', String(root.dataset.theme === 'dark'));
    apply();
    control.hidden = false;
    control.addEventListener('click', () => {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      apply();
    });
  });
})();
