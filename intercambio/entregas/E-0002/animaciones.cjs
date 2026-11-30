// Ejecuta las funciones originales sin modificar las hojas. No simula el DOM ni certifica ritmo visual.
const fs=require('fs'),vm=require('vm'),path=require('path');
const root=path.resolve(__dirname,'../../..');const out={};
for(const file of fs.readdirSync(path.join(root,'determinantes/lote28')).filter(x=>/^H(0[1-8]|10|11)_/.test(x))){
 const source=fs.readFileSync(path.join(root,'determinantes/lote28',file),'utf8');
 const code=source.slice(source.indexOf('function dtSuave'),source.lastIndexOf('OA.boot();'));
 const scenes={};const ctx={Math,OA:{scene:(n,s)=>scenes[n]=s,num:(v,d)=>Number(v).toFixed(d).replace('.','{,}')},oaPar:()=>{}};vm.createContext(ctx);vm.runInContext(code,ctx);
 const captures=[];
 const cases={ 'det2-vivo':{b:1,d:.34},'det3-vivo':{h:.01},'prop-vivo':{k:.01,t:0},'tras-vivo':{b:3.98},'prod-vivo':{k:.01},'cramer-vivo':{m:.509},'not-vivo':{a:.51},'esc-vivo':{k:.01} };
 for(const [name,s] of Object.entries(scenes)){
  let v=cases[name]||Object.fromEntries((s.sliders||[]).map(x=>[x.id,x.value]));
  // los nombres concretos difieren entre hojas: aplica el caso al último escenario continuo
  if(!cases[name] && s.sliders?.[0]?.id!=='paso'){
   const h=file.slice(0,3);v=({H01:{b:1,d:.34},H02:{h:.01},H04:{k:.01,t:0},H05:{b:3.98},H06:{k:.01},H08:{m:.509},H10:{a:.51},H11:{k:.01}})[h]||v;
  }
  if (name==='det2-vivo') { v={}; s.anim.apply(.377,v); }
  const texts=[],labels={};const noop=()=>{};
  const canvas={clientWidth:340};const c=new Proxy({canvas,measureText:t=>({width:String(t).length*6}),fillText:(t)=>texts.push(String(t))},{get:(o,k)=>k in o?o[k]:noop});
  const S=new Proxy({ctx:c,C:{ink:'#222',sec:'#15a',alt:'#292',tan:'#922',rise:'#a60',muted:'#666'},world:s.world,X:x=>20+x*40,Y:y=>300-y*40,lab:(id,x,y,ax,ay,on)=>labels[id]={x,y,on}}, {get:(o,k)=>k in o?o[k]:noop});
  let error=null;try{s.draw(S,v)}catch(e){error=String(e)}
  const result={scene:name,state:v,texts,caption:s.caption?.(v),readout:s.readout?.(v),error};
  if(s.anim?.apply){ const animation={};s.anim.apply(.12,animation);result.progress_012=animation; }
  captures.push(result);
 }
 out[file]=captures;
}
fs.writeFileSync(path.join(__dirname,'animaciones.json'),JSON.stringify(out,null,2));
console.log(Object.entries(out).map(([f,a])=>({hoja:f,escenas:a.map(x=>({scene:x.scene,error:x.error,estado:x.state,mensajes:x.texts.filter(t=>/cero|paralela|aplast|signo/.test(t)),caption:x.caption}))})));
