(function(){
  if(window.__csbIniciado) return; window.__csbIniciado=true;
  function iniciar(){
    var doc=document;

    // menu mobile
    var burger=doc.querySelector('.csb .burger'), gaveta=doc.querySelector('.csb .gaveta');
    if(burger&&gaveta){
      var fecha=function(){gaveta.classList.remove('aberta');burger.setAttribute('aria-expanded','false');doc.body.style.overflow='';};
      burger.addEventListener('click',function(){
        var aberto=gaveta.classList.toggle('aberta');
        burger.setAttribute('aria-expanded',aberto);
        doc.body.style.overflow=aberto?'hidden':'';
      });
      gaveta.querySelectorAll('a').forEach(function(a){a.addEventListener('click',fecha);});
      doc.addEventListener('keydown',function(e){if(e.key==='Escape')fecha();});
    }

    // marca o item do menu da página atual
    var caminho=location.pathname.replace(/\/+$/,'');
    doc.querySelectorAll('.csb .menu a, .csb .gaveta a').forEach(function(a){
      var h=(a.getAttribute('href')||'').replace(/\/+$/,'');
      if(h && h!=='' && caminho===h) a.classList.add('ativo');
    });

    // ano no rodapé
    doc.querySelectorAll('.csb-ano').forEach(function(el){el.textContent=new Date().getFullYear();});

    // copiar chave PIX
    doc.querySelectorAll('.csb [data-copiar]').forEach(function(bt){
      bt.addEventListener('click',function(){
        var txt=bt.getAttribute('data-copiar');
        var ok=function(){
          var t=doc.querySelector('.csb .toast');
          if(!t){t=doc.createElement('div');t.className='toast';t.setAttribute('role','status');(bt.closest('.csb')||doc.body).appendChild(t);}
          t.textContent='Chave PIX copiada!';t.classList.add('mostra');
          setTimeout(function(){t.classList.remove('mostra');},2200);
        };
        if(navigator.clipboard){navigator.clipboard.writeText(txt).then(ok,function(){prompt('Copie a chave PIX:',txt);});}
        else{prompt('Copie a chave PIX:',txt);}
      });
    });

    var reduz=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!('IntersectionObserver' in window)||reduz){
      doc.querySelectorAll('.csb .revela').forEach(function(el){el.classList.add('visivel');});
      return;
    }

    // entrada suave
    var io=new IntersectionObserver(function(ents){
      ents.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('visivel'); io.unobserve(e.target);} });
    },{threshold:.12,rootMargin:'0px 0px -40px 0px'});
    doc.querySelectorAll('.csb .revela').forEach(function(el){io.observe(el);});

    // contador dos números
    var fmt=function(n){return n.toLocaleString('pt-BR');};
    var io2=new IntersectionObserver(function(ents){
      ents.forEach(function(e){
        if(!e.isIntersecting) return; io2.unobserve(e.target);
        var el=e.target, alvo=+el.dataset.conta, pre=el.dataset.prefixo||'', suf=el.dataset.sufixo||'', t0=null, dur=1600;
        function passo(t){ if(!t0)t0=t; var p=Math.min((t-t0)/dur,1), ease=1-Math.pow(1-p,3);
          el.textContent=pre+fmt(Math.round(alvo*ease))+suf; if(p<1) requestAnimationFrame(passo); }
        requestAnimationFrame(passo);
      });
    },{threshold:.5});
    doc.querySelectorAll('.csb [data-conta]').forEach(function(el){io2.observe(el);});
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',iniciar); else iniciar();
})();
