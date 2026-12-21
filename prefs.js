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
  // Only an explicit saved choice may redirect a direct homepage visit.
  const target=get();
  if(!legacy&&!location.hash&&document.documentElement.lang==='de'&&target!=='de'&&languages.includes(target)&&!location.search){
    location.replace(target+'/'+(file?'index.html':''));
  }
  return {get,save,file};
})();