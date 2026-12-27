'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.resolve(__dirname, '../free-tools/theme.js'), 'utf8');

function execute({ua='Mozilla/5.0 (Windows NT 10.0)', touch=0, saved=null, storageError=false}={}) {
  const root={dataset:{}};
  const events={};
  const button={hidden:true,attributes:{},setAttribute(k,v){this.attributes[k]=v},addEventListener(k,fn){events[k]=fn}};
  let writes=0, reads=0;
  vm.runInNewContext(source,{
    document:{documentElement:root,getElementById:()=>button,addEventListener:(k,fn)=>{events[k]=fn}},
    navigator:{userAgent:ua,maxTouchPoints:touch},
    localStorage:{getItem(k){reads++;assert.equal(k,'unclp.theme');if(storageError)throw Error('denied');return saved},
      setItem(){writes++},removeItem(){writes++}},
    screen:{width:390,height:844},matchMedia:()=>({matches:touch>0})
  });
  events.DOMContentLoaded();
  return {root,button,events,get writes(){return writes},get reads(){return reads}};
}
test('desktop defaults to light; theme switches reliably without writes',()=>{
  const x=execute();assert.equal(x.root.dataset.theme,'light');assert.equal(x.button.hidden,false);
  assert.equal(x.button.attributes['aria-pressed'],'false');x.events.click();
  assert.equal(x.root.dataset.theme,'dark');assert.equal(x.button.attributes['aria-pressed'],'true');
  x.events.click();assert.equal(x.root.dataset.theme,'light');assert.equal(x.writes,0);assert.equal(x.reads,1);
});
test('phone defaults to dark',()=>{
  assert.equal(execute({ua:'iPhone Mobile',touch:5}).root.dataset.theme,'dark');
  assert.equal(execute({ua:'Android Mobile',touch:5}).root.dataset.theme,'dark');
});
test('tablet defaults to light',()=>{
  assert.equal(execute({ua:'iPad Mobile',touch:5}).root.dataset.theme,'light');
});
test('existing preference respected, invalid preference ignored',()=>{
  assert.equal(execute({saved:'dark'}).root.dataset.theme,'dark');
  assert.equal(execute({ua:'iPhone',saved:'light'}).root.dataset.theme,'light');
  assert.equal(execute({saved:'invalid'}).root.dataset.theme,'light');
});
test('storage-denied environment still works',()=>{
  const x=execute({storageError:true});assert.equal(x.root.dataset.theme,'light');
  x.events.click();assert.equal(x.root.dataset.theme,'dark');assert.equal(x.writes,0);
});
