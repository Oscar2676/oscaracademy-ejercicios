import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const {Presentation}=await import(path.join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES,'@oai/artifact-tool/dist/artifact_tool.mjs'));
const D=path.dirname(fileURLToPath(import.meta.url));const J=JSON.parse(await fs.readFile(path.join(D,'modelo_v7.json'),'utf8'));
const P=Presentation.create({slideSize:{width:1280,height:720}});const maps=[];const geometry=[];
const palette=['#1f5f8a','#2e6b3e','#a85f00','#8a1f2d'];
function txt(slide,name,text,x,y,w,h,size=22,color='#241a1c',family='Noto Sans',bold=false){
 const s=slide.shapes.add({geometry:'textbox',name,position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
 s.text=text;s.text.style={fontSize:size,typeface:family,color,bold,wrap:true};s.text.insets=0;return s;
}
function bg(slide,name,x,y,w,h,fill,stroke='none'){return slide.shapes.add({geometry:'rect',name,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:stroke==='none'?0:1}});}
function eq(slide,name,math,x,y,w,h,size,step,map){
 txt(slide,name,'FORMULA',x,y,w,h,size);map.push({name,math,step,size});
}
function lines(text,width,size){let n=0;for(const p of text.split('\n')) n+=Math.max(1,Math.ceil(p.length/(width/(size*.49))));return n;}
for(const s of J.slides){
 const slide=P.slides.add();slide.background.fill='#ffffff';const map=[];const prefix=`s${s.id}`;
 txt(slide,`${prefix}.title`,s.title,42,35,1045,72,40,'#8a1f2d','Noto Serif',true);
 txt(slide,`${prefix}.code`,`Cálculo integral · CI-RIEMANN · v7 · Lámina ${s.id}/33`,44,9,900,24,13,'#6d5f62');
 txt(slide,`${prefix}.logo`,'Espacio reservado\nlogotipo oficial',1115,26,125,56,12,'#6d5f62');
 bg(slide,`${prefix}.topline`,42,112,1198,3,'#8a1f2d');
 txt(slide,`${prefix}.footer`,J.credit+' · CI-RIEMANN · v7 · Pendiente de APR',42,677,1196,28,12,'#6d5f62');
 const hasGraph=s.primitives.length>0;const x=hasGraph?590:58,w=hasGraph?640:1164;let font=22;
 function heights(fs){return s.blocks.map(b=>lines(b.text,w-28,fs)*(fs*1.25)+(b.math?55:0)+(b.table?(b.table.length*31+8):0)+24);}
 let hh=heights(font);while(hh.reduce((a,b)=>a+b,0)>535 && font>17){font-=.5;hh=heights(font);}
 const scale=Math.min(1,535/hh.reduce((a,b)=>a+b,0));let y=128;
 s.blocks.forEach((b,i)=>{
  const step=i+1,h=hh[i]*scale,co=palette[i%4],name=`${prefix}.step${step}`;
  bg(slide,name+'.bg',x,y,w,h-8,co+'/7');bg(slide,name+'.bar',x,y,4,h-8,co);
  let yy=y+9;const th=lines(b.text,w-28,font)*font*1.25*scale;
  txt(slide,name+'.text',b.text,x+13,yy,w-28,th+2,font*scale);yy+=th+4;
  map.push({name:name+'.bg',step});map.push({name:name+'.bar',step});map.push({name:name+'.text',step});
  if(b.math){eq(slide,name+'.math',b.math,x+14,yy,w-30,49*scale,Math.max(19,font),step,map);yy+=52*scale;}
  if(b.table){
   const cw=(w-30)/b.table[0].length;
   b.table.forEach((row,ri)=>row.forEach((cell,ci)=>{
    const nm=name+`.cell.${ri}.${ci}`;if(ri===0)bg(slide,nm+'.shade',x+14+ci*cw,yy+ri*31*scale,cw,30*scale,co+'/10');
    eq(slide,nm,cell,x+15+ci*cw,yy+ri*31*scale,cw-2,29*scale,19,step,map);
    if(ri===0)map.push({name:nm+'.shade',step});
   }));
  }
  geometry.push({slide:s.id,step,y,height:h,fontSize:font*scale});y+=h;
 });
 if(hasGraph){
  txt(slide,prefix+'.caption','Qué muestra: '+s.graph_caption,42,130,510,48,16,'#1f5f8a','Noto Sans',true);
  txt(slide,prefix+'.reading','Cómo leer: '+s.graph_read,42,177,510,76,13,'#6d5f62');
  const sc=.85,ox=42,oy=254;
  s.primitives.forEach((p,k)=>{
   const name=`${prefix}.graph.${k}`,step=p.step||1;
   if(p.type==='math'){eq(slide,name,p.math,ox+p.x*sc,oy+p.y*sc,p.w*sc,p.h*sc,16,step,map);return;}
   if(p.type==='rect'){
    bg(slide,name,ox+p.x*sc,oy+p.y*sc,Math.max(.1,p.w*sc),Math.max(.1,p.h*sc),(p.fill||'#ffffff').slice(0,7)+'/15',p.stroke);
   } else {
    const xs=p.points.map(x=>x[0]),ys=p.points.map(x=>x[1]);const minx=Math.min(...xs),miny=Math.min(...ys);const ww=Math.max(1,Math.max(...xs)-minx),hh=Math.max(1,Math.max(...ys)-miny);
    const commands=p.points.map(([x,y],i)=>({[i?'lineTo':'moveTo']:{x:x-minx,y:y-miny}}));
    slide.shapes.add({geometry:'custom',name,position:{left:ox+minx*sc,top:oy+miny*sc,width:ww*sc,height:hh*sc},fill:p.fill?(p.fill.length>7?p.fill.slice(0,7)+'/15':p.fill+'/15'):'none',line:{fill:p.stroke,width:p.width,style:p.dash?'dashDot':'solid'},customPaths:[{width:ww,height:hh,commands}]});
   }
   map.push({name,step});
  });
  txt(slide,prefix+'.graphcredit',J.credit,42,652,510,18,10,'#6d5f62');
 }
 slide.speakerNotes.text='Contenido y pasos: fuente_v7.json y modelo_v7.json.\n'+J.sources.map(x=>x.name+' · '+x.section+' · '+x.url+' · '+x.comparison).join('\n')+'\nBorrador para revisión cruzada. No se ha probado en PowerPoint. Logotipo oficial pendiente.';
 maps.push(map);
}
await fs.writeFile(path.join(D,'_build','mapa_pptx.json'),JSON.stringify(maps,null,2));
await fs.writeFile(path.join(D,'_build','geometria.json'),JSON.stringify(geometry,null,2));
const b=await P.export({format:'pptx'});await fs.writeFile(path.join(D,'_build','base_artifact.pptx'),new Uint8Array(await b.arrayBuffer()));
// Previews of native text/geometry before OMML insertion; not evidence of final equation rendering.
for(const i of [0,3,8,20,28,32]){
 try{const im=await P.export({slide:P.slides.items[i],format:'png',scale:.8});await fs.writeFile(path.join(D,'_build',`base-${i+1}.png`),new Uint8Array(await im.arrayBuffer()));}catch(e){console.log('preview',i+1,String(e).slice(0,160));}
}
console.log('Base editable creada:',P.slides.items.length,'láminas');
