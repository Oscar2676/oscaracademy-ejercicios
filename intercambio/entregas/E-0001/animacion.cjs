// Ejecuta exclusivamente la definición sis-vivo de la hoja, en un contexto aislado.
// Sin navegador, red, escritura de la hoja ni sustitución del clasificador original.
const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(path.resolve(__dirname,'../../../determinantes/lote28/H09_resolucion_de_sistemas_de_ecuaciones_lineales_por_determinantes.html'),'utf8');
const start=html.indexOf("OA.scene('sis-vivo'");
assert(start>=0);
const source=html.slice(start,html.indexOf('OA.boot();',start));
let scene;
const sandbox={OA:{scene:(name,value)=>{scene=value},num:x=>String(x)},dtSuave:t=>t*t*(3-2*t),dtPasos:r=>r,dtEtq:()=>({L(){},fin(){}}),dtQue(){}};
vm.runInNewContext(source,sandbox);
function run(p){
  const v={};scene.anim.apply(p,v);
  const texts=[];
  const ctx=new Proxy({fillText:t=>texts.push(t)},{get:(o,k)=>k in o?o[k]:()=>{}});
  scene.draw({C:{},ctx,X:x=>x,Y:y=>y,line(){}},v);
  const D=v.m-4,DX=4*v.m-2*v.f,DY=v.f-8;
  const exactType=D!==0?'unica':DY!==0?'ninguna':'infinitas';
  return {p,m:v.m,f:v.f,Delta:D,Delta_x:DX,Delta_y:DY,
    tipo_del_sistema:exactType,x:D?DX/D:null,y:D?DY/D:null,
    mensaje_dibujo:texts.find(t=>/soluci|punto de corte/.test(t)),
    caption:scene.caption(v),lectura:scene.readout(v)};
}
const examples=[run(.48),run(.98)];
assert(examples[0].tipo_del_sistema==='unica');
assert(examples[0].mensaje_dibujo.includes('no tiene solución'));
assert(examples[0].lectura.at(-1).includes('solución única'));
assert(examples[1].tipo_del_sistema==='ninguna');
assert(examples[1].mensaje_dibujo.includes('infinitas soluciones'));
assert(examples[1].lectura.at(-1).includes('no tiene solución'));
fs.writeFileSync(path.join(__dirname,'animacion.json'),JSON.stringify(examples,null,2)+'\n');
console.log('Reproducidas 2 contradicciones del código original durante autoplay.');
