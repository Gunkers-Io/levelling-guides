/* ===== shared twink layer (same file in every guide) ===== */
const TW=%TWINK%;const TWC=%CLASSCFG%;
let TWM=ls.get('remix-tw-mode','twink'),TWS='Weapon';
const twAt=(s,L=LVL)=>{let r=null;for(const x of TW[s]||[])if(x[0]<=L)r=x;return r};
const twNext=(s,L=LVL)=>(TW[s]||[]).find(x=>x[0]>L);
const twEn=(s,L=LVL)=>{let r=null;for(const e of TWC.ench[s]||[])if(e[0]<=L)r=e;return r};
const twIt=s=>{const x=twAt(s);if(x)return {n:x[2],i:x[3],q:x[4],l:x[0],src:x[6],st:x[7]};const w=TWC.white[s];return w?{n:w[0],i:w[1],q:1,l:1,src:w[2],st:['No level requirement'],w:1}:null};
const twIc=(s,it,nx)=>`<span class="tw-i q${it?it.q:0}">${it?`<img src="${IC(it.i)}" alt="">`:''}${nx&&nx[0]-LVL<=5?`<u>${nx[0]}</u>`:''}</span>`;
function twTip(k){const [t,a,b]=k.split('|');if(t==='b'){const x=TWC.buffs[+a];return `<div class="tt-n" style="color:#ffd76a">${esc(x[0])}</div><div class="tt-d">${esc(x[2])}</div><div class="tt-b">${esc(x[3])}</div>`}
 let it,L=0;if(b!=null){const x=(TW[a]||[])[+b];it={n:x[2],i:x[3],q:x[4],l:x[0],src:x[6],st:x[7]}}else it=twIt(a);
 if(!it)return `<div class="tt-n">${esc(a)}</div><div class="tt-d">Nothing worth buying at this level.</div>`;const e=twEn(a,Math.max(LVL,it.l)),nx=twNext(a);
 return `<div class="tt-ic"><img src="${IC(it.i)}" alt=""><div><div class="tt-n qc${it.q}">${esc(it.n)}</div><div class="tt-s">${esc(a)}</div></div></div><div style="font-size:12.5px;color:#fff">${it.st.map(z=>`<div${/^Requires/.test(z)&&it.l>LVL?' style="color:#ff5a5a"':''}>${esc(z)}</div>`).join('')}</div>${e?`<div style="color:#1eff00;font-size:13px">${esc(e[1])}: ${esc(e[2])}</div>`:''}<div class="tt-b">${esc(it.src)}</div>${b==null&&nx?`<div class="tt-why">Next: ${esc(nx[2])} at ${nx[0]}</div>`:''}`}
const TWL=TWC.left,TWR=TWC.right;
const twSlot=s=>{const it=twIt(s),e=twEn(s),nx=twNext(s);return `<button type="button" class="tw-s" data-tws="${s}" data-tw="i|${s}" aria-pressed="${s===TWS}">${twIc(s,it,nx)}<span style="min-width:0"><span class="n ${it?'qc'+it.q:''}">${it?esc(it.n):s}</span>${it&&e?`<span class="e">${esc(e[2])}</span>`:`<span class="l">${it?s:nx?'First upgrade at '+nx[0]:'Nothing to buy'}</span>`}</span></button>`};
/* the RestedXP outline: chapters that cover a level */
function rtCov(L){const a=RUN.filter(r=>r.a<=L&&(L<r.b||r.a===r.b&&r.a===L));return a.length?a:[RUN[RUN.length-1]]}
function rtNow(){return ROUTE[RUN.indexOf(rtCov(LVL)[0])]}
const rtLv=r=>r.a===r.b?r.a:r.a+'–'+r.b;
const rtTag=r=>(r.d?'<span class="rt-t d">Dungeon</span>':'')+(r.o?'<span class="rt-t">Optional</span>':'')+(r.tr?'<span class="rt-t">Trainer stop</span>':'');
const rtRow=(r,c)=>`<div class="rt-r ${r.d?'dg ':''}${c}"><span class="v">${rtLv(r)}</span><span><b>${esc(r.n)}</b>${rtTag(r)}<small>${esc(r.t)}${r.p.length?` <span class="rt-p">Quests from: ${r.p.map(esc).join(', ')}.</span>`:''}</small></span></div>`;
function rtRender(){const C=rtCov(LVL),nd=RUN.find(r=>r.d&&r.a>LVL),nt=TWC.note.filter(n=>LVL>=n[0]&&LVL<n[1]);
 $('rtK').textContent='On the route at level '+LVL;
 $('rtB').innerHTML=C.map(r=>rtRow(r,'now')).join('')+nt.map(n=>`<div class="rt-n">${esc(n[2])}</div>`).join('')+(nd?`<p class="tw-m">Next dungeon: <b>${esc(nd.n)}</b> at ${nd.a}. Collect its quests in ${nd.p.map(esc).join(', ')}.</p>`:'');
 $('route').innerHTML=[[1,20],[20,30],[30,40],[40,50],[50,61]].map(([a,b])=>{const R=RUN.filter(r=>r.a>=a&&r.a<b),on=LVL>=a&&(LVL<b||b>60);return `<details class="rt-g"${on?' open':''}><summary>${a}–${Math.min(b,60)}<span>${R.filter(r=>r.d).length} dungeons</span></summary>${R.map(r=>rtRow(r,C.includes(r)?'now':r.b<=LVL?'past':'')).join('')}</details>`}).join('')}
const twBuffs=()=>TWC.buffs.map((b,i)=>`<div class="tw-bf"><span class="tw-i" data-tw="b|${i}" tabindex="0"><img src="${IC(b[1])}" alt=""></span><span><b>${esc(b[0])}</b><small>${esc(b[4])}</small></span></div>`).join('');
const twCtx=()=>`Fully twinked run (gear bought or mailed). Kit at level ${LVL}: ${[...TWL,...TWR].map(x=>{const i=twIt(x),e=twEn(x);return i?x+' '+i.n+(e?' ('+e[1]+' '+e[2]+')':''):''}).filter(Boolean).join('; ')}. World buffs: ${TWC.buffs.map(b=>b[0]+': '+b[2]).join(' ')} Class notes on the route: ${TWC.note.map(n=>n[0]+'-'+n[1]+' '+n[2]).join(' ')} The route is an outline of RestedXP's Forever Horde Dungeon Guide.`;
const TWF=[['level',/^Trainer/],['talents',/^Point by point|^Compare/],['quests',/details/i],['dungeons',/^RXP setup|^Your role|^Forever rules/],['gear',/ledger|enchant|belt|consumable|budget|rules/i]];
(function twSetup(){
 const home=document.querySelector('.view[data-v=home]'),gear=document.querySelector('.view[data-v=gear]'),lvl=document.querySelector('.view[data-v=level]');
 const h=document.createElement('div');h.className='tw-h';h.innerHTML=`<div class="panel"><span class="k" id="twHk"></span><div class="tw-strip" id="twHs"></div><p class="tw-m" id="twHn"></p><div class="tw-n"><button type="button" class="tbtn" data-go="gear">Open the full kit</button></div></div><div class="panel"><span class="k" id="rtK"></span><div class="rt" id="rtB"></div><div class="tw-n"><button type="button" class="tbtn" data-go="level">See the whole route</button></div></div></div>`;$('hCards').after(h);
 const rest=document.createElement('div');rest.id='twSelf';rest.style.cssText='display:flex;flex-direction:column;gap:14px';const vh=gear.querySelector('.vh');[...gear.children].forEach(c=>{if(c!==vh&&c.tagName!=='STYLE'&&!c.classList.contains('foot'))rest.appendChild(c)});
 const seg=document.createElement('div');seg.className='seg';seg.style.alignSelf='flex-start';seg.setAttribute('role','group');seg.setAttribute('aria-label','Gear source');seg.innerHTML=`<button type="button" data-twm="twink">Twinked · buy it</button><button type="button" data-twm="self">${TWC.selfName}</button>`;
 const tw=document.createElement('div');tw.id='twKit';tw.style.cssText='display:flex;flex-direction:column;gap:14px';tw.innerHTML=`<div class="panel"><div class="tw-doll"><div class="tw-col" id="twL"></div><div class="tw-stage" id="twStage"><b id="twLv"></b></div><div class="tw-col" id="twR"></div></div></div><div class="tw-g"><div class="panel"><span class="k" id="twPk"></span><div class="tw-path" id="twP"></div></div><div style="display:flex;flex-direction:column;gap:14px"><div class="panel"><span class="k">World buffs</span><div style="display:flex;flex-direction:column;gap:12px">${twBuffs()}</div></div><div class="panel"><span class="k">Before you start</span><ul class="tight">${TWC.start.map(x=>`<li>${x}</li>`).join('')}</ul></div></div></div><footer class="foot">${TWC.src}</footer>`;
 vh.after(seg,tw,rest);
 const sp=document.createElement('div');sp.className='panel';sp.innerHTML=`<span class="k">Travel speed</span><div class="tl-sp" id="twSp"></div>`;lvl.querySelector('.panel').after(sp);
 for(const [v,re] of TWF)document.querySelectorAll(`.view[data-v=${v}] .panel`).forEach(p=>{const k=p.querySelector(':scope>.k');if(!k||!re.test(k.textContent))return;p.classList.add('fold');k.tabIndex=0;k.setAttribute('role','button');k.setAttribute('aria-expanded','false')});
 const flip=k=>k.setAttribute('aria-expanded',String(k.parentElement.classList.toggle('open')));
 document.addEventListener('click',e=>{const t=e.target,k=t.closest('.fold>.k');if(k){flip(k);return}let b=t.closest('[data-twm]');if(b){TWM=b.dataset.twm;ls.set('remix-tw-mode',TWM);renderAll();return}b=t.closest('[data-tws]');if(b){TWS=b.dataset.tws;twRender();document.querySelector(`[data-tws="${TWS}"]`)?.focus({preventScroll:true})}});
 document.addEventListener('keydown',e=>{const k=e.target.closest&&e.target.closest('.fold>.k');if(k&&(e.key==='Enter'||e.key===' ')){e.preventDefault();flip(k)}});
})();
let twH=null;try{twH=window.Hero3D&&Hero3D.mount(TWC.cls)}catch(e){}
if(twH)document.body.classList.add('has3d');
const twPlace=()=>{if(!twH)return;if(VIEW==='gear'&&TWM==='twink')twH.to($('twStage'));else if(VIEW==='home')twH.to(document.querySelector('.scene'))};
/* the Level tab's gear cards follow the twinked kit while that mode is on */
function twCards(){if(TWM!=='twink')return;const S=[...TWL,...TWR],nx=S.map(s=>[s,twNext(s)]).filter(x=>x[1]).sort((a,b)=>a[1][0]-b[1][0])[0],w=twIt('Weapon'),e=twEn('Weapon');
 document.querySelectorAll('#cards .card').forEach(c=>{const k=c.querySelector('.k');if(!k)return;const t=k.textContent;const put=(h,s,q,i,n,d)=>{c.classList.remove('acc');c.innerHTML=`<span class="k">${h}</span><span class="v" style="display:flex;gap:10px;align-items:center" data-tw="i|${s}" tabindex="0"><span class="tw-i q${q}"><img src="${IC(i)}" alt=""></span><span class="qc${q}">${esc(n)}</span></span><span class="s">${esc(d)}</span>`};
  if(/^(Next upgrade|Craft|Next craft)/i.test(t)){if(nx)put('Next to buy',nx[0],nx[1][4],nx[1][3],nx[1][2],`Level ${nx[1][0]} · ${nx[0]} · ${nx[1][6]}`)}else if(/^(Weapon|Wand)/i.test(t)&&w)put('Weapon','Weapon',w.q,w.i,w.n,`${e?e[1].replace('2H Weapon - ','')+': '+e[2]+' · ':''}${w.src}`)})}
function twRender(){twCards();
 const S=[...TWL,...TWR];$('twHk').textContent='Your twinked kit at level '+LVL;$('twHs').innerHTML=S.filter(s=>twIt(s)).map(s=>`<span data-tw="i|${s}" tabindex="0">${twIc(s,twIt(s),twNext(s))}</span>`).join('');
 const nx=S.map(s=>[s,twNext(s)]).filter(x=>x[1]).sort((a,b)=>a[1][0]-b[1][0])[0];$('twHn').innerHTML=nx?`Next to buy: <b>${esc(nx[1][2])}</b> (${nx[0].toLowerCase()}) at level ${nx[1][0]}.`:'Every slot is done. The next upgrades come from dungeons.';
 document.querySelectorAll('[data-twm]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.twm===TWM)));
 rtRender();$('twKit').style.display=TWM==='twink'?'flex':'none';$('twSelf').style.display=TWM==='twink'?'none':'flex';
 const g=document.querySelector('.view[data-v=gear] .vh'),ch=g.querySelector('.chain');if(ch)ch.style.display=TWM==='twink'?'none':'';if(TWM==='twink'){g.querySelector('.num').textContent='GEAR · FULLY TWINKED';$('gTitle').textContent='Your kit at level '+LVL;$('gLede').innerHTML=TWC.lede}else g.querySelector('.num').textContent=TWC.selfNum;
 $('twL').innerHTML=TWL.map(twSlot).join('');$('twR').innerHTML=TWR.map(twSlot).join('');$('twLv').textContent='Level '+LVL;
 const P=TW[TWS]||[],cur=twAt(TWS),w=TWC.white[TWS],en=(TWC.ench[TWS]||[]);$('twPk').textContent=TWS+' · what to buy, and when';
 $('twP').innerHTML=(en.length?en.map(e=>`<p class="tw-m"><b style="color:#7fe08a">${esc(e[1])}</b>${e[0]>1?' from '+e[0]:''}: ${esc(e[2])}. ${esc(e[3]||'')}</p>`).join(''):'')+(w?`<div class="tw-r ${cur?'past':'now'}"><span class="v">1</span><span class="tw-i"><img src="${IC(w[1])}" alt=""></span><span><b class="qc1">${esc(w[0])}</b><small>${esc(w[2])}</small></span></div>`:'')+P.map((x,i)=>`<div class="tw-r ${x===cur?'now':x[0]<=LVL?'past':''}" data-tw="i|${TWS}|${i}"><span class="v">${x[0]}</span><span class="tw-i q${x[4]}"><img src="${IC(x[3])}" alt=""></span><span><b class="qc${x[4]}">${esc(x[2])}</b><small>${esc(x[6])}</small></span></div>`).join('')+(!P.length&&!w?'<p class="tw-m">Nothing buyable beats what quests and dungeons give you here.</p>':'');
 let sp=TWC.speed.filter(x=>x[0]<=LVL).pop();$('twSp').innerHTML=TWC.speed.map(x=>`<div class="${x===sp?'on':''}"><b>${x[0]}</b>${esc(x[1])}</div>`).join('');twPlace()}
/* outside Claude there is nobody to ask: on the website the button becomes a way back to the start page */
if(!window.claude){const b=$('askBtn');toggleAsk=function(){};if(/\.github\.io$/.test(location.hostname)){const a=document.createElement('a');a.className='tbtn';a.href='./';a.style.textDecoration='none';a.textContent='All guides';b.after(a)}b.hidden=true;b.style.display='none'}
const twRA=renderAll;renderAll=function(){twRA();twRender()};const twGo=go;go=function(v){twGo(v);twPlace()};
