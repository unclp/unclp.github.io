// Language storage is independent of the manual sun/moon switch.
const preferences=(()=>{
  const file=location.protocol==='file:';
  const languages=['de','en','fr','nl'];
  function get(){
    try{
      const v=localStorage.getItem('unclp.language');
      return languages.includes(v)?v:null;
    }catch{return null}
  }
  function save(v){
    try{
      if(v===null)localStorage.removeItem('unclp.language');
      else if(languages.includes(v))localStorage.setItem('unclp.language',v);
      return get()===v;
    }catch{return false}
  }
  // Old shared fragments still reach their section, but can never force a theme.
  const legacy=location.hash.match(/^#view-(?:light|dark)(?:-(.*))?$/);
  if(legacy){
    try{history.replaceState(null,'',location.pathname+location.search+(legacy[1]?'#'+legacy[1]:''))}catch{}
  }
  const first=(navigator.languages?.[0]||navigator.language||'de').toLowerCase().split('-')[0];
  const target=get()||first;
  if(document.documentElement.dataset.page==="home"&&!legacy&&!location.hash&&document.documentElement.lang==='de'&&target!=='de'&&languages.includes(target)&&!location.search){
    location.replace(target+'/'+(file?'index.html':''));
  }
  return {get,save,file};
})();
if(document.documentElement.dataset.page==='home'){
 const owners={"innovation":"systems.html","profil-2":"systems.html","orchestrierung":"systems.html","architektur":"systems.html","wissen":"systems.html","uebergabe":"systems.html","consulting":"consulting.html","route-info":"consulting.html","profil-1":"consulting.html","profil-4":"consulting.html","aufnahme":"consulting.html","shadow-ai":"consulting.html","rollen":"consulting.html","qualifizierung":"consulting.html","praxis":"consulting.html","reporting":"consulting.html","aenderungen":"consulting.html","lecture":"lecture.html","creative":"creative.html","klang":"creative.html","stimme":"creative.html","digitalprodukt":"creative.html","musik":"creative.html","material":"library.html","catalog":"library.html","query":"library.html","reihe":"library.html","ausgabe-01":"library.html","ausgabe-02":"library.html","ausgabe-03":"library.html","ausgabe-04":"library.html","ausgabe-05":"library.html","ausgabe-06":"library.html","ausgabe-07":"library.html","ausgabe-08":"library.html","ausgabe-09":"library.html","ausgabe-10":"library.html","ausgabe-11":"library.html","ausgabe-12":"library.html","ausgabe-13":"library.html","ausgabe-14":"library.html","ausgabe-15":"library.html","ausgabe-16":"library.html","ausgabe-17":"library.html","gesamtband":"library.html","arbeitshilfen":"library.html","insights":"insights.html","beitrag-15":"insights.html","beitrag-13":"insights.html","beitrag-03":"insights.html","ueber":"profile.html","bio-heading":"profile.html","profil-3":"profile.html","portfolio":"profile.html","learning-platforms":"profile.html"};
 function forward(){
 const key=location.hash.slice(1);
 if(Object.hasOwn(owners,key))location.replace(owners[key]+location.search+location.hash);
 else if(key==='leistungen'||key==='oekosystem') location.replace('#wege');
 }
 forward();
 addEventListener('hashchange',forward);
}