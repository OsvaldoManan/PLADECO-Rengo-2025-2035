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
