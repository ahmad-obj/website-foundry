// Original dependency-free examples. Call the returned cleanup on unmount.
export function mountMotion(root = document) {
  const signalController = new AbortController();
  const {signal} = signalController;
  const all = selector => [...root.querySelectorAll(selector)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const roomy = matchMedia('(min-width: 760px) and (min-height: 580px)');
  const tracks = all('[data-track]');
  const reveals = all('[data-reveal]');
  let raf = 0, observer;
  const pending = new Set();
  const clamp = n => Math.max(0, Math.min(1, n));
  function update() {
    raf = 0;
    const measures = tracks.map(el => el.getBoundingClientRect());
    tracks.forEach((el, i) => {
      if (!el.hasAttribute('data-pinned')) return;
      const r = measures[i];
      const value = clamp(-r.top / Math.max(1, r.height - innerHeight));
      // Hold the assembled pose at both ends for legibility.
      const p = clamp((value - .1) / .8);
      el.style.setProperty('--progress', p.toFixed(4));
    });
  }
  function schedule() { if (!raf) raf = requestAnimationFrame(update); }
  function configure() {
    observer?.disconnect();
    pending.forEach(a => a.cancel());
    pending.clear();
    for (const el of tracks) {
      el.toggleAttribute('data-pinned', !reduce.matches && roomy.matches);
      el.style.removeProperty('--progress');
    }
    update();
    if (reduce.matches || !('IntersectionObserver' in window)) return;
    observer = new IntersectionObserver(entries => {
      for (const {target, isIntersecting} of entries) {
        if (!isIntersecting) continue;
        observer.unobserve(target);
        if (!target.animate || target.dataset.revealed) continue;
        target.dataset.revealed = 'yes';
        const a = target.animate([
          {clipPath:'inset(0 8% 0 0)',transform:'translateX(-10px)'},
          {clipPath:'inset(0)',transform:'none'}
        ], {duration:440,easing:'cubic-bezier(.18,.74,.22,1)'});
        pending.add(a);
        a.onfinish = a.oncancel = () => pending.delete(a);
      }
    }, {threshold:0});
    reveals.forEach(el => observer.observe(el));
  }
  for (const query of [reduce,roomy]) query.addEventListener('change',configure,{signal});
  window.addEventListener('scroll',schedule,{passive:true,signal});
  window.addEventListener('resize',schedule,{signal});
  window.addEventListener('pageshow',schedule,{signal});
  const sizes = window.ResizeObserver && new ResizeObserver(schedule);
  tracks.forEach(el => sizes?.observe(el));
  for (const control of all('[data-press]')) {
    const surface=control.closest('[data-impression]');
    if (!surface) continue;
    control.addEventListener('click',()=>{
      const pressed=control.getAttribute('aria-pressed')!=='true';
      control.setAttribute('aria-pressed',String(pressed));
      surface.toggleAttribute('data-printed',pressed);
    },{signal});
  }
  for (const slider of all('[data-split]')) {
    const set=()=>slider.closest('[data-comparison]')?.style.setProperty('--split',slider.value+'%');
    slider.addEventListener('input',set,{signal});
    set();
  }
  configure();
  return () => {
    signalController.abort();
    observer?.disconnect();
    sizes?.disconnect();
    pending.forEach(a=>a.cancel());
    cancelAnimationFrame(raf);
    for (const el of tracks) {
      el.removeAttribute('data-pinned');
      el.style.removeProperty('--progress');
    }
  };
}

// For an existing router's DOM commit, after data loads. Never replay a failed commit.
let previous;
export function changeView(commit) {
  previous?.skipTransition();
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches)
    return Promise.resolve().then(commit);
  const t=document.startViewTransition(commit);
  previous=t;
  const clear=()=>{ if (previous===t) previous=undefined; };
  t.finished.then(clear,clear);
  return t.updateCallbackDone;
}
