/* diseno/interfaz.js · v45.470 · detalles de interacción del rediseño. No toca datos ni cálculos. */
(function(){
  document.addEventListener('click',function(e){
    var t=e.target.closest&&e.target.closest('[data-busca],[data-ds]');if(!t)return;
    if(t.hasAttribute('data-busca')){
      if(typeof openCmdPalette!=='function')return;openCmdPalette();
      var i=document.getElementById('cmdInput');if(i){i.value=t.getAttribute('data-busca');i.dispatchEvent(new Event('input',{bubbles:true}));i.focus();}
    }else if(t.getAttribute('data-ds')==='subir'){
      window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
    }else if(typeof window.toggleA11y==='function')window.toggleA11y();
  });
})();
/* v45.472 · diagrama de fuentes del PLADECO: pestañas alrededor del logo. Sin este script se ven los cuatro textos. */
document.addEventListener('DOMContentLoaded',function(){
  var r=document.getElementById('fuentesPladeco');if(!r)return;
  var T=[].slice.call(r.querySelectorAll('[role=tab]'));r.classList.add('js');
  function ver(t,foco){
    T.forEach(function(x){var on=x===t,k=x.id.slice(4);x.classList.toggle('on',on);x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;
      document.getElementById('fpp-'+k).classList.toggle('on',on);r.querySelector('.fp-arco[data-k="'+k+'"]').classList.toggle('on',on);});
    if(foco)t.focus();
  }
  T.forEach(function(t,i){
    t.addEventListener('click',function(){ver(t);
      /* en celular el texto queda bajo la rueda: se acerca si no se alcanza a ver */
      var d=r.querySelector('.fp-det'),y=d.getBoundingClientRect().top;
      if(innerWidth<=900&&y>innerHeight*.6)window.scrollBy({top:y-innerHeight*.45,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});});
    t.addEventListener('keydown',function(e){var k=e.key,n=k==='ArrowRight'||k==='ArrowDown'?i+1:k==='ArrowLeft'||k==='ArrowUp'?i+3:k==='Home'?0:k==='End'?3:-1;
      if(n<0)return;e.preventDefault();ver(T[n%4],true);});
  });
  ver(T[0]);
});
