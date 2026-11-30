
'use strict';
function showThrough(article,level){
 const total=Number(article.dataset.total);const old=Number(article.dataset.shown||1);level=Math.min(total,Math.max(old,level));article.dataset.shown=String(level);
 article.querySelectorAll('[data-step]').forEach(el=>{if(Number(el.dataset.step)<=level){el.classList.remove('unrevealed');el.classList.add('revealed');el.removeAttribute('aria-hidden');}});
 article.querySelector('.progress').textContent='Paso '+level+' de '+total;
 article.querySelector('.next').disabled=level>=total;
}
function nextStep(article){showThrough(article,Number(article.dataset.shown||1)+1);}
document.querySelectorAll('article').forEach(a=>{a.querySelector('.next').addEventListener('click',()=>nextStep(a));showThrough(a,1);});
document.getElementById('show-all').addEventListener('click',()=>document.querySelectorAll('article').forEach(a=>showThrough(a,Number(a.dataset.total))));
document.addEventListener('keydown',e=>{
 if(e.key!=='ArrowRight'||e.altKey||e.ctrlKey||e.metaKey||['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName))return;
 let a=e.target.closest('article');if(!a){a=[...document.querySelectorAll('article')].find(a=>a.getBoundingClientRect().bottom>150&&Number(a.dataset.shown)<Number(a.dataset.total));}
 if(a){e.preventDefault();nextStep(a);}
});
