/* UPA-WTA-001 | Public write-only client. Disabled until release approval. */
(() => {
  'use strict';
  const CONFIG = Object.freeze({enabled:false, endpoint:'https://unclp-traffic-collector.peter-schmithuisen.workers.dev/collect', siteOrigin:'https://unclp.github.io'});
  if(!CONFIG.enabled || location.origin!==CONFIG.siteOrigin || !CONFIG.endpoint) return;
  let endpoint;
  try {endpoint=new URL(CONFIG.endpoint);} catch {return;}
  if(endpoint.protocol!=='https:' || endpoint.pathname!=='/collect' || endpoint.search || endpoint.hash || endpoint.username || endpoint.password) return;
  const paths={'/':'de','/index.html':'de','/en/':'en','/en/index.html':'en','/fr/':'fr','/fr/index.html':'fr','/nl/':'nl','/nl/index.html':'nl'};
  const lang=paths[location.pathname];
  if(!lang || document.documentElement.lang!==lang) return; // No learning/test tracking.
  const privacy=document.querySelector('#datenschutz');
  if(!privacy) return; // No collection without a consent control.
  const KEY='unclp.analytics-consent.v1', TTL=180*86400000;
  const messages={
    de:['Freiwillige Besucherstatistik','Mit Ihrer Zustimmung zählen wir Seitenaufrufe und ausgewählte Linkklicks. Erfasst werden Sprachversion, grobe Herkunft, Viewport-Größe und ungefähres Land. Cloudflare verarbeitet die technisch nötigen Verbindungsdaten; unsere Datenbank speichert keine IP-Adressen oder Besucherkennungen. Tagesaggregate werden nach 90 Tagen gelöscht. Die Auswahl wird für höchstens 180 Tage auf diesem Gerät gespeichert. Sie können sie jederzeit hier widerrufen. Ohne Zustimmung bleibt die Website vollständig nutzbar.','Besucherstatistik erlauben','Speicherung bzw. Analyse ist in diesem Browser nicht verfügbar.'],
    en:['Optional visitor statistics','With your permission we count page views and selected link clicks. We collect site language, broad traffic source, viewport class and approximate country. Cloudflare processes necessary connection data; our database stores no IP addresses or visitor identifiers. Daily aggregates are deleted after 90 days. Your choice is saved on this device for at most 180 days and can be withdrawn here at any time. The site works without consent.','Allow visitor statistics','Storage or analytics is unavailable in this browser.'],
    fr:['Statistiques de fréquentation facultatives','Avec votre accord, nous comptons les pages consultées et certains clics sur des liens. Nous collectons la langue du site, la catégorie de provenance, la taille approximative de la fenêtre et le pays approximatif. Cloudflare traite les données de connexion nécessaires ; notre base ne conserve ni adresses IP ni identifiants de visiteurs. Les agrégats journaliers sont supprimés après 90 jours. Votre choix est conservé sur cet appareil pendant 180 jours au maximum et peut être retiré ici à tout moment. Le site fonctionne sans consentement.','Autoriser les statistiques','Le stockage ou les statistiques sont indisponibles dans ce navigateur.'],
    nl:['Vrijwillige bezoekersstatistieken','Met uw toestemming tellen wij paginaweergaven en geselecteerde linkklikken. We verzamelen de taal van de site, een globale herkomstcategorie, de grootteklasse van het venster en het geschatte land. Cloudflare verwerkt de noodzakelijke verbindingsgegevens; onze database bewaart geen IP-adressen of bezoekers-ID’s. Dagaggregaten worden na 90 dagen verwijderd. Uw keuze wordt op dit apparaat maximaal 180 dagen bewaard en kan hier altijd worden ingetrokken. De site werkt ook zonder toestemming.','Bezoekersstatistieken toestaan','Opslag of statistieken zijn niet beschikbaar in deze browser.']
  };
  const msg=messages[lang];
  function privacySignal(){return navigator.globalPrivacyControl===true || navigator.doNotTrack==='1' || window.doNotTrack==='1';}
  function consent(){
    if(privacySignal()) return false;
    try {
      const expiration=Number(localStorage.getItem(KEY));
      if(expiration>Date.now() && expiration<=Date.now()+TTL) return true;
      if(expiration) localStorage.removeItem(KEY);
    } catch {}
    return false;
  }
  const area=document.createElement('section');
  area.id='traffic-consent';
  const heading=document.createElement('h3');heading.textContent=msg[0];
  const info=document.createElement('p');info.textContent=msg[1];
  const label=document.createElement('label');
  const box=document.createElement('input');box.type='checkbox';box.autocomplete='off';
  label.append(box,document.createTextNode(' '+msg[2]));
  const status=document.createElement('p');status.setAttribute('role','status');status.hidden=true;status.textContent=msg[3];
  area.append(heading,info,label,status);
  privacy.querySelector('summary')?.after(area);
  if(!area.isConnected)return;
  function refresh(){box.checked=consent();box.disabled=privacySignal();status.hidden=!privacySignal();}
  function source(){
    if(!document.referrer)return 'direct-or-unknown';
    try{
      const u=new URL(document.referrer), h=u.hostname.toLowerCase().replace(/^www\./,'');
      if(u.origin===location.origin)return 'internal';
      if(['google.com','google.de','google.fr','google.nl','google.co.uk','bing.com','duckduckgo.com','search.yahoo.com','ecosia.org'].includes(h))return 'search';
      if(h==='linkedin.com'||h.endsWith('.linkedin.com'))return 'linkedin';
      if(['facebook.com','instagram.com','tiktok.com','x.com','twitter.com','youtube.com','youtu.be','reddit.com'].some(domain=>h===domain||h.endsWith('.'+domain)))return 'social';
      return 'other';
    }catch{return 'direct-or-unknown';}
  }
  function send(data){
    if(!consent())return;
    try{void fetch(endpoint.href,{method:'POST',headers:{'Content-Type':'text/plain;charset=UTF-8'},body:JSON.stringify(data),credentials:'omit',referrerPolicy:'no-referrer',redirect:'error',cache:'no-store',keepalive:true}).catch(()=>{});}catch{}
  }
  let viewed=false;
  function pageview(){
    if(viewed || !consent() || document.visibilityState!=='visible')return;
    viewed=true;
    const viewport=innerWidth<600?'small':innerWidth<1024?'medium':'large';
    send({type:'view',language:lang,source:source(),viewport});
  }
  box.addEventListener('change',()=>{
    try{
      if(box.checked && !privacySignal()){
        localStorage.setItem(KEY,String(Date.now()+TTL));
      }else localStorage.removeItem(KEY);
      refresh();pageview();
    }catch{box.checked=false;status.hidden=false;}
  });
  document.addEventListener('visibilitychange',()=>{refresh();pageview();});
  addEventListener('pageshow',()=>{refresh();pageview();});
  addEventListener('storage',e=>{if(e.key===KEY||e.key===null){refresh();pageview();}});
  document.addEventListener('click',e=>{
    if(!e.isTrusted||!consent())return;
    const anchor=e.target.closest?.('a[href]');if(!anchor)return;
    const href=anchor.getAttribute('href');
    let action;
    if(/^mailto:/i.test(href))action='contact-email';
    else if(/^tel:/i.test(href))action='contact-phone';
    else{
      let u;try{u=new URL(href,location.href);}catch{return;}
      if(u.origin!==location.origin)return;
      if(u.pathname===location.pathname && ['#consulting','#lecture','#innovation','#creative'].includes(u.hash))action=u.hash.slice(1);
      else if(/^\/nachweise\/[a-z0-9._-]+$/i.test(u.pathname))action='certificate-link';
      else if(/^\/publikationen\/[a-z0-9._-]+\.pdf$/i.test(u.pathname))action='publication-link';
      else if(['/ki-expedition.html','/wissenskontrolle.html'].includes(u.pathname))action='learning-link';
    }
    if(action)send({type:'action',action});
  },{capture:true});
  refresh();pageview();
})();
