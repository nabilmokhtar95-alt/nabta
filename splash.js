/* nabta app-style splash: short, skippable, once per session */
(function(){try{if(sessionStorage.getItem('nabtaSplash'))return;sessionStorage.setItem('nabtaSplash','1')}catch(e){}
var game=/game\.html/.test(location.pathname);
var css='#nsp{position:fixed;inset:0;z-index:99999;display:grid;place-items:center;background:radial-gradient(120% 90% at 50% 20%,#bdf0f2 0%,#6fd0d6 55%,#14a9b0 100%);overflow:hidden;transition:opacity .45s ease,transform .45s ease;cursor:pointer}'
+'#nsp.out{opacity:0;transform:scale(1.06);pointer-events:none}'
+'#nsp .ray{position:absolute;left:50%;top:42%;width:170vmax;height:170vmax;translate:-50% -50%;background:repeating-conic-gradient(rgba(255,255,255,.22) 0 9deg,transparent 9deg 20deg);animation:nspr 14s linear infinite;opacity:.8}'
+'@keyframes nspr{to{rotate:360deg}}'
+'#nsp .c{position:relative;display:grid;justify-items:center;gap:14px}'
+'#nsp img.l{width:min(64vw,300px);height:auto;filter:drop-shadow(0 12px 14px rgba(0,60,70,.3));animation:nspl .75s cubic-bezier(.2,1.5,.4,1) both}'
+'@keyframes nspl{0%{opacity:0;scale:.3;translate:0 40px}100%{opacity:1;scale:1;translate:0 0}}'
+'#nsp img.m{width:min(34vw,150px);height:auto;filter:drop-shadow(0 8px 8px rgba(0,60,70,.3));animation:nspm .7s cubic-bezier(.3,1.6,.5,1) .35s both}'
+'@keyframes nspm{0%{opacity:0;translate:0 60px;rotate:-8deg}100%{opacity:1;translate:0 0;rotate:0}}'
+'#nsp .bar{width:min(46vw,190px);height:7px;border-radius:9px;background:rgba(255,255,255,.45);overflow:hidden;margin-top:6px}'
+'#nsp .bar b{display:block;height:100%;width:100%;border-radius:9px;background:#fff;transform-origin:right;animation:nspb 1.3s ease-in-out .2s both}'
+'@keyframes nspb{from{scale:0 1}to{scale:1 1}}'
+'#nsp .lf{position:absolute;width:20px;height:28px;border-radius:2px 18px 2px 18px;background:#8fd45f;opacity:.0;animation:nspf 2.2s ease-out both}'
+'@keyframes nspf{0%{opacity:0;translate:0 30px;scale:.3}30%{opacity:.85}100%{opacity:0;translate:var(--dx) -120px;scale:1;rotate:200deg}}'
+'@media (prefers-reduced-motion:reduce){#nsp *{animation-duration:.01s!important;animation-delay:0s!important}}';
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
var d=document.createElement('div');d.id='nsp';d.setAttribute('aria-hidden','true');
var lv='';[[-90,'22%'],[70,'70%'],[-40,'34%'],[110,'58%'],[30,'46%']].forEach(function(p,i){lv+='<i class="lf" style="--dx:'+p[0]+'px;left:'+p[1]+';top:58%;animation-delay:'+(0.3+i*.18)+'s"></i>'});
d.innerHTML='<div class="ray"></div>'+lv+'<div class="c"><img class="l" src="img/logo.webp" alt="">'+(game?'<img class="m" src="img/n_pose_wave.webp" alt="">':'')+'<div class="bar"><b></b></div></div>';
function mount(){document.body.appendChild(d)}
if(document.body)mount();else document.addEventListener('DOMContentLoaded',mount);
var gone=0;function bye(){if(gone)return;gone=1;d.classList.add('out');setTimeout(function(){d.remove();st.remove()},500)}
d.addEventListener('click',bye);setTimeout(bye,game?1900:1500);
window.addEventListener('load',function(){setTimeout(function(){if(!gone&&performance.now()>1700)bye()},0)});
})();
