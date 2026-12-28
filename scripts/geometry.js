() => {
  const flags = [];
  const root = document.documentElement;
  const label = el => el.tagName + (el.id ? '#' + el.id : '') + ' ' +
    (el.getAttribute('aria-label') || el.textContent || '').trim().replace(/\s+/g,' ').slice(0,45);
  const visible = el => {
    for (let p=el;p;p=p.parentElement) {
      const s=getComputedStyle(p);
      if (s.display==='none'||s.visibility==='hidden'||Number(s.opacity)<.05) return false;
    }
    const r=el.getBoundingClientRect();
    return r.width>0 && r.height>0 && r.bottom>0 && r.top<innerHeight;
  };
  const intersect = (a,b) => Math.max(0,Math.min(a.right,b.right)-Math.max(a.left,b.left)) *
    Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top));
  if (root.scrollWidth>root.clientWidth+1) flags.push(['page-overflow',root.scrollWidth-root.clientWidth]);
  const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  // Composite text and its background separately through transparent ancestors.
  const rgb = value => {
    if(!/^rgba?\(/.test(value)) return null;
    const [r,g,b,a=1]=value.match(/[\d.]+/g).map(Number);
    return [r,g,b,a];
  };
  const over=(front,back)=>{
    const a=front[3]+back[3]*(1-front[3]);
    return [...front.slice(0,3).map((c,i)=>(c*front[3]+back[i]*back[3]*(1-front[3]))/(a||1)),a];
  };
  const luminance=rgba=>rgba.slice(0,3).reduce((sum,c,i)=>{
    const x=c/255;
    return sum+[.2126,.7152,.0722][i]*(x<=.04045?x/12.92:((x+.055)/1.055)**2.4);
  },0);
  function contrast(el,pseudo=null){
    const style=getComputedStyle(el,pseudo);
    let ink=rgb(style.color),paper=[0,0,0,0];
    const unknown=()=>flags.push(['review-contrast',label(el),pseudo||'text']);
    if(!ink) return unknown();
    if(pseudo) ink[3]*=Number(style.opacity);
    for(let p=el;p;p=p.parentElement){
      const css=getComputedStyle(p);
      const bg=rgb(css.backgroundColor);
      if(!bg||css.mixBlendMode!=='normal'||css.filter!=='none'||(paper[3]<1&&css.backgroundImage!=='none')) return unknown();
      ink=over(ink,bg);paper=over(paper,bg);
      ink[3]*=Number(css.opacity);paper[3]*=Number(css.opacity);
    }
    const canvas=[255,255,255,1];
    const a=luminance(over(ink,canvas)),b=luminance(over(paper,canvas));
    const ratio=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
    const size=parseFloat(style.fontSize);
    const min=size>=24||(parseFloat(style.fontWeight)>=700&&size>=56/3)?3:4.5;
    if(ratio<min) flags.push(['low-contrast',label(el),ratio.toFixed(2),min,pseudo||'text']);
  }
  const lines=[];
  const checked=new Set();
  while(walker.nextNode()){
    const node=walker.currentNode, el=node.parentElement;
    if (!node.textContent.trim() || !el || el.closest('script,style,svg,template,option,noscript') || !visible(el)) continue;
    const range=new Range();
    range.selectNodeContents(node);
    for (const r of range.getClientRects()) {
      if(r.width<1||r.height<1||r.bottom<0||r.top>innerHeight) continue;
      if (r.left < -1 || r.right > innerWidth+1) flags.push(['text-offscreen',label(el)]);
      for (let p=el;p&&p!==document.body;p=p.parentElement) {
        const css=getComputedStyle(p), b=p.getBoundingClientRect();
        if ((['hidden','clip'].includes(css.overflowX)&&(r.left<b.left-2||r.right>b.right+2)) ||
            (['hidden','clip'].includes(css.overflowY)&&(r.top<b.top-2||r.bottom>b.bottom+2))) {
          flags.push(['possible-clip',label(el),label(p)]); break;
        }
      }
      if(!checked.has(el)){contrast(el);checked.add(el)}
      lines.push({el,r});
    }
  }
  const media=[...document.querySelectorAll('img,video,canvas,svg,button,input,textarea,select,[data-qa-object]')]
    .filter(visible).map(el=>({el,r:el.getBoundingClientRect()}));
  lines.sort((a,b)=>a.r.top-b.r.top);
  for(let i=0;i<lines.length;i++){
    const {el,r}=lines[i];
    for(let j=i+1;j<lines.length&&lines[j].r.top<r.bottom;j++){
      const b=lines[j];
      if(el!==b.el&&intersect(r,b.r)>.08*Math.min(r.width*r.height,b.r.width*b.r.height))
        flags.push(['text-collision',label(el),label(b.el)]);
    }
    for (const b of media) {
      if (!el.contains(b.el)&&!b.el.contains(el)&&intersect(r,b.r)>.1*r.width*r.height)
        flags.push(['text-object',label(el),label(b.el)]);
    }
  }
  for (const parent of document.querySelectorAll('section,nav,main,header,footer,[data-qa-align],ul,ol,article')) {
    const kids=[...parent.children].filter(visible);
    const rects=kids.map(k=>k.getBoundingClientRect());
    for(let i=0;i<kids.length;i++) for(let j=i+1;j<kids.length;j++){
      for(const edge of ['left','top','right']){
        const d=Math.abs(rects[i][edge]-rects[j][edge]);
        if(d>.6&&d<4) flags.push(['near-alignment',edge,d.toFixed(1),label(kids[i]),label(kids[j])]);
      }
    }
  }
  for(const el of document.querySelectorAll('a,button,input,select,textarea,[role=button]')){
    if(!visible(el))continue;
    if(el.matches('input,textarea')&&!el.disabled){
      if(el.value) contrast(el);
      else if(el.placeholder) contrast(el,'::placeholder');
    }
    const r=el.getBoundingClientRect(), x=r.x+r.width/2,y=r.y+r.height/2;
    if(x>=0&&y>=0&&x<innerWidth&&y<innerHeight){
      const top=document.elementFromPoint(x,y);
      if(top&&!el.contains(top)&&!top.contains(el)&&!el.disabled) flags.push(['covered-control',label(el),label(top)]);
    }
    if(el.matches('a')&&(!el.getAttribute('href')||el.getAttribute('href')==='#')) flags.push(['check-link',label(el)]);
    if(el.matches('a[href^="#"]')&&el.hash.length>1&&!document.getElementById(el.hash.slice(1))) flags.push(['check-fragment',label(el)]);
  }
  for (const img of [...document.images].filter(visible)) {
    if(!img.hasAttribute('alt')) flags.push(['missing-alt',label(img)]);
    if(img.complete&&!img.naturalWidth) flags.push(['broken-image',label(img)]);
  }
  return [...new Set(flags.map(f=>JSON.stringify(f)))].map(f=>JSON.parse(f));
}
