// Top Formal Wear — shared interactions
document.addEventListener('DOMContentLoaded',function(){
  // Mobile nav
  var burger=document.querySelector('.burger'),nav=document.querySelector('nav');
  if(burger&&nav){burger.addEventListener('click',function(){nav.classList.toggle('open')});}
  // Custom cursor
  var cur=document.querySelector('.cursor');
  if(cur&&window.matchMedia('(pointer:fine)').matches){
    document.addEventListener('mousemove',function(e){cur.style.left=e.clientX+'px';cur.style.top=e.clientY+'px';});
    document.querySelectorAll('a,button,.card,.cat').forEach(function(el){
      el.addEventListener('mouseenter',function(){cur.classList.add('big')});
      el.addEventListener('mouseleave',function(){cur.classList.remove('big')});
    });
  }
  // Reveal on scroll
  var io=new IntersectionObserver(function(entries){entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});},{threshold:.12});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
  // Featured slider
  var slides=document.querySelector('.slides');
  if(slides){
    var total=slides.children.length,idx=0,timer;
    var dotsWrap=document.querySelector('.dots');
    for(var i=0;i<total;i++){var d=document.createElement('button');d.setAttribute('aria-label','Go to slide '+(i+1));(function(n){d.addEventListener('click',function(){go(n);reset();});})(i);dotsWrap.appendChild(d);}
    var dots=dotsWrap.children;
    function go(n){idx=(n+total)%total;slides.style.transform='translateX(-'+(idx*100)+'%)';for(var j=0;j<total;j++){dots[j].classList.toggle('on',j===idx);}}
    function reset(){clearInterval(timer);timer=setInterval(function(){go(idx+1)},5200);}
    var prev=document.querySelector('.prev'),next=document.querySelector('.next');
    if(prev)prev.addEventListener('click',function(){go(idx-1);reset();});
    if(next)next.addEventListener('click',function(){go(idx+1);reset();});
    var startX=null;
    slides.addEventListener('touchstart',function(e){startX=e.touches[0].clientX},{passive:true});
    slides.addEventListener('touchend',function(e){if(startX===null)return;var dx=e.changedTouches[0].clientX-startX;if(Math.abs(dx)>45)go(idx+(dx<0?1:-1));startX=null;reset();},{passive:true});
    go(0);reset();
  }
  // Newsletter form (no backend: guides readers to Pinterest weekly edits)
  var form=document.querySelector('.newsletter form');
  if(form){form.addEventListener('submit',function(e){e.preventDefault();var note=form.parentElement.querySelector('.note');if(note){note.innerHTML='Thank you! Weekly formal wear edits are posted first on <a href="https://www.pinterest.com/topformalwear/" target="_blank" rel="noopener" style="color:#fff;text-decoration:underline">our Pinterest</a> — follow along there so you never miss a look.';}form.reset();});}
});
// Product carousels
document.addEventListener('DOMContentLoaded',function(){
 document.querySelectorAll('.carousel-wrap').forEach(function(w){
  var c=w.querySelector('.carousel');
  var p=w.querySelector('.car-btn.prev'),n=w.querySelector('.car-btn.next');
  if(p)p.addEventListener('click',function(){c.scrollBy({left:-520,behavior:'smooth'})});
  if(n)n.addEventListener('click',function(){c.scrollBy({left:520,behavior:'smooth'})});
 });
});
