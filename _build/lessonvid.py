# Krátká videa k formátům lekcí (Foundational, Engine, Power, Complete).
# Videa jsou česky a mluví se v nich o Praze Na Knížecí, proto jen na české hlavní stránce a na stránce Praha.

VIDEOS = {
    "f": ("foundational", "Foundational", 49),
    "e": ("engine", "Engine", 42),
    "p": ("power", "Power", 48),
    "c": ("complete", "Complete", 42),
}


def card(key):
    slug, name, sec = VIDEOS[key]
    return f'''<button type="button" class="lv" data-v="{slug}" data-n="{name}" aria-label="Pustit video o lekci {name}">
            <span class="lv-thumb"><img loading="lazy" decoding="async" src="/img/lekce-{slug}.webp" alt="" width="54" height="96"><i aria-hidden="true">▶</i></span>
            <span class="lv-txt"><b>Pusť si video</b><small>Co tě na lekci čeká · {sec} s</small></span>
          </button>'''


CSS = """<style>
.lv{display:flex;align-items:center;gap:14px;width:100%;margin-top:4px;padding:10px;background:transparent;border:1px solid var(--line);border-radius:var(--radius);color:var(--fg);font:inherit;text-align:left;cursor:pointer;transition:border-color .2s,background .2s}
.lv:hover,.lv:focus-visible{border-color:var(--red-hi);background:rgba(196,29,62,.08);outline:none}
.lv-thumb{position:relative;flex:0 0 54px;height:96px;border-radius:6px;overflow:hidden;background:#000}
.lv-thumb img{width:100%;height:100%;object-fit:cover;display:block;opacity:.85}
.lv-thumb i{position:absolute;inset:0;display:grid;place-items:center;font-style:normal;font-size:18px;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)}
.lv-txt{display:flex;flex-direction:column;gap:4px;min-width:0}
.lv-txt b{font-weight:700;font-size:16px}
.lv-txt small{color:var(--muted);font-size:13px;line-height:1.3}
.lv-dlg{padding:0;border:0;background:transparent;max-width:min(420px,92vw);width:100%;overflow:visible}
.lv-dlg::backdrop{background:rgba(0,0,0,.82)}
.lv-dlg video{display:block;width:100%;max-height:86vh;aspect-ratio:9/16;background:#000;border-radius:var(--radius)}
.lv-x{position:absolute;top:-44px;right:0;width:36px;height:36px;border:1px solid rgba(255,255,255,.4);border-radius:50%;background:rgba(0,0,0,.5);color:#fff;font-size:20px;line-height:1;cursor:pointer}
.lv-x:hover{border-color:#fff}
</style>"""

JS = """<script>
(function(){
  var d,v;
  function make(){
    d=document.createElement('dialog');d.className='lv-dlg';
    d.innerHTML='<button type="button" class="lv-x" aria-label="Zavřít video">×</button><video controls playsinline preload="none" width="720" height="1280"></video>';
    document.body.appendChild(d);v=d.querySelector('video');
    d.querySelector('.lv-x').onclick=function(){d.close()};
    d.addEventListener('click',function(e){if(e.target===d)d.close()});
    d.addEventListener('close',function(){v.pause()});
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.lv');if(!b)return;
    if(!d)make();
    var s=b.getAttribute('data-v');
    v.poster='/img/lekce-'+s+'.webp';v.src='/video/'+s+'.mp4';
    v.setAttribute('aria-label','Video o lekci '+b.getAttribute('data-n'));
    if(d.showModal)d.showModal();else d.setAttribute('open','');
    var p=v.play();if(p&&p.catch)p.catch(function(){});
    if(window.gtag)gtag('event','lesson_video_play',{video_title:'Lekce '+b.getAttribute('data-n')});
  });
})();
</script>"""
