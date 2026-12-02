import json,sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shell5 import page4
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'understanding.json')))
def vi(q):
    q=q.lower(); return 0 if 'landing' in q else 1 if 'partly' in q else 2 if 'open' in q else 3
tree=[];units=[];LAND={}
for gi,g in enumerate(P):
    G={'n':g['n'],'i':g.get('i',''),'items':[]}
    for ui,u in enumerate(g['u']):
        iid=f'{gi}.{ui}'; G['items'].append({'id':iid,'n':u['n'],'i':u.get('i','')})
        ts=[g['t'][i] for i in u['t']]; land=ts[0]; LAND[iid]=land.get('p','')
        for fi,f in enumerate(ts[1:]):
            a=land['k'][fi] if fi<len(land['k']) else {}
            pos=sorted([{'v':vi(k['q']),'s':1 if 'simple story' in k['q'] else 0,'f':k['f'],'m':k.get('m','')} for k in f['k']],key=lambda p:p['v'])
            units.append({'it':iid,'q':f['t'].rstrip('?')+'?','a':a.get('f',''),'p':f.get('p',''),'pos':pos})
    tree.append(G)
site={'tree':tree,'units':units,'noun':['fight','fights'],'LINKS':[['The ten best papers →','https://jere-mee-as.github.io/tenbestpapers/']],'LAND':LAND,'by':'discipline',
 'INTRO':'Every field’s big fights, and which way the evidence is leaning.'}
import re
for u in units:
    u['p']=re.sub(r'\n*\s*Where it[’\']s landing:.*$','',u['p'],flags=re.S).strip()
    for p in u['pos']:
        m=p.pop('m','');parts=m.split('\n\n');desc=[];who=work=ev=''
        for para in parts:
            for line in para.split('\n'):
                if line.startswith('Who:'):who=line[4:].strip()
                elif line.startswith('Best work:'):work=line[10:].strip()
                elif line.startswith('The evidence:'):ev=line[13:].strip()
                elif line.strip():desc.append(line.strip())
        p['d']=' '.join(desc);p['who']=who;p['w']=[w.strip() for w in re.split(r';\s*',work) if w.strip()];p['ev']=ev
site['NOAUTO']=1
site['EMPTY']='Pick a question. Each side, who holds it, and the work to read will show here.'
site['INTRO']='Every field’s big fights, and which way the evidence is leaning. Pick a question to see each side, who holds it, and the work to read.'
theme=r'''
:root{--bg:#22362c;--fg:#efede2;--fg2:#dcdfd3;--dim:#a9bcb0;--line:#3b5246;--line2:#30473b;--acc:#f6e27f;--hov:#2a4035;--sel:#2f4a3c;--hl:rgba(246,226,127,.35);--panel:#1b2c23;--bar:#1b2c23;--field:rgba(0,0,0,.2);
--display:"Source Serif 4",Georgia,serif;--text:"Source Serif 4",Georgia,serif;--label:"Source Serif 4",Georgia,serif;--dispw:600;--displs:-.01em;--V0:#8fd19e;--V1:#ecd37a;--V2:#b9c7be;--V3:#f0a08c;color-scheme:dark}
body{font-size:15.5px}
#say{font-size:24px}
.gh{font-weight:600;font-size:14.5px}.sub,.crumb .c,.d .lab,.hw h3,.hg .hgr h4{font:500 12px var(--mono);letter-spacing:.02em;color:var(--dim)}
.row .p1{font:600 17px/1.3 var(--text);color:var(--fg)}
.row .p2{font-size:15px;color:var(--fg2);margin-top:3px}
.row[aria-selected=true] .p1{color:var(--acc)}
.vp{display:inline-block;font:500 11px/1 var(--mono);padding:3px 7px 3px;border-radius:3px;background:color-mix(in srgb,var(--c) 16%,transparent);color:color-mix(in srgb,var(--c) 80%,var(--fg2));white-space:nowrap}
.ss{font:500 11.5px var(--mono);color:var(--V3);margin-left:8px}
.row .meta{margin-top:7px}
.d h3{font:600 23px/1.25 var(--text);color:var(--fg);margin-top:4px}
.d .ans{font-size:17px;line-height:1.5;color:var(--acc)}
.d h3{font:600 24px/1.25 var(--text)!important;margin:2px 0 16px!important}
.land{background:rgba(255,255,255,.035);border-left:2px solid color-mix(in srgb,var(--acc) 55%,transparent);padding:12px 16px 14px;margin:0 0 22px;border-radius:0 6px 6px 0}
.land .lb{display:block;font:500 11px var(--mono);color:var(--dim);opacity:.8;margin-bottom:4px}
.land p{margin:0;font-size:18px;line-height:1.45;color:var(--fg)}
.pzh{font:500 11px var(--mono);color:var(--dim);opacity:.75;margin:0 0 8px}.pzh span{opacity:.75}
.pcd{border:1px solid var(--line2);border-left:2px solid color-mix(in srgb,var(--c) 60%,transparent);border-radius:0 8px 8px 0;margin:0 0 8px;background:rgba(0,0,0,.12)}
.pcd summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) 18px;gap:4px 10px;padding:11px 14px 12px}
.pcd summary::-webkit-details-marker{display:none}
.pcd .top{grid-column:1;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.pcd .pt{grid-column:1;font-size:15px;line-height:1.45;color:var(--fg2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.pcd[open] .pt{display:block}
.pcd .pt b{color:var(--fg);font-weight:600}
.pcd .pm{grid-column:2;grid-row:1/3;align-self:center;width:18px;height:18px;position:relative}
.pcd .pm::before,.pcd .pm::after{content:"";position:absolute;left:3px;right:3px;top:8px;height:1.5px;background:var(--dim);transition:transform .2s}
.pcd .pm::after{transform:rotate(90deg)}.pcd[open] .pm::after{transform:rotate(0)}
.pcd:hover{border-color:var(--c)}
.pcd .more{padding:0 14px 14px;border-top:1px solid var(--line2);margin-top:2px}
.pcd .more .ds{font-size:14.5px;line-height:1.55;color:var(--fg2);margin:10px 0 0}
.pcd .more .who{margin:12px 0 4px;font-size:14px;color:var(--fg2)}.pcd .more .who span{display:block;font:500 10.5px var(--mono);color:var(--dim);opacity:.75;margin-bottom:2px}
.pcd ul{list-style:none;margin:0;padding:0}.pcd li{font-size:14px;padding:2px 0}.pcd li::before{content:"↗ ";color:var(--acc);font-size:12px}
.pcd .ss{font:500 11px var(--mono);color:var(--dim);opacity:.8}
.bg{margin-top:18px;font-size:14.5px;color:var(--fg2)}.bg summary{cursor:pointer;font:500 12px var(--mono);color:var(--dim);padding:6px 0}.bg p{line-height:1.6;margin:6px 0 0;white-space:pre-line}
.d .ctx{font-size:15px;line-height:1.6;color:var(--fg2);white-space:pre-line}
.ps{border-top:1px solid var(--line);padding:14px 0}
.ps .f{font-size:16px;line-height:1.45;margin:8px 0 6px}.ps .f b{font-weight:700;color:var(--fg)}
.ps .ds{font-size:14.5px;line-height:1.55;color:var(--fg2);margin:0 0 8px}
.ps .who{font-size:13.5px;color:var(--dim);margin:0 0 6px}
.ps ul{list-style:none;margin:0 0 6px;padding:0}.ps li{font-size:14.5px;padding:3px 0}
.ps li::before{content:"↗ ";color:var(--acc);font-size:12px}
.ps details{font-size:14px;color:var(--dim)}.ps summary{cursor:pointer;font:500 12px var(--mono);color:var(--dim);padding:4px 0}
.ps details p{margin:4px 0 0;line-height:1.55;color:var(--fg2)}
.lead{color:var(--fg2)!important}.clamp{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;cursor:pointer}.clamp.open{display:block}
.vbar{display:flex;height:44px;border-radius:4px;overflow:hidden;margin:4px 0 10px;gap:2px}
.vbar .vs{display:flex;align-items:center;padding:0 10px;background:var(--c);color:#16231c;font:500 13px var(--mono);white-space:nowrap;overflow:hidden;min-width:0}
.vbar .vs b{font:600 18px var(--text);margin-right:7px}
.vnote{font-size:14px;color:var(--dim);margin:0 0 8px}
.fr{grid-template-columns:minmax(0,1fr) 150px;padding:10px 0;align-items:baseline;max-width:820px}
.row .pc{display:block;font:500 11.5px var(--mono);color:var(--dim);margin-top:4px}
.row .p2.onsel{margin-top:6px;color:var(--acc)}
:root{--navbg:#1a2b22}
nav{padding-top:10px!important}
.sbh{display:block;width:100%;text-align:left;padding:8px 18px;font:600 15px var(--text);color:var(--fg)}.sbh[aria-current=true]{color:var(--acc)}
.segs{display:grid;grid-template-columns:repeat(5,1fr);gap:4px;margin:8px 12px 6px;padding:4px;background:rgba(0,0,0,.22);border-radius:8px}
.segs button{display:flex;align-items:center;justify-content:center;height:36px;border-radius:5px;color:var(--dim)}
.segs button .ic{font-size:18px;color:var(--fg2)}
.segs button:hover{background:var(--hov);color:var(--fg)}
.segs button[aria-pressed=true]{background:var(--acc);color:#1a2b22}.segs button[aria-pressed=true] .ic{color:#1a2b22}
.gl{margin:14px 18px 6px;font:600 21px var(--text);color:var(--fg);letter-spacing:-.01em}
.fd{display:flex;justify-content:space-between;align-items:baseline;width:100%;text-align:left;padding:10px 18px;font:500 16px var(--text);color:var(--fg2);border-top:1px solid var(--line2)}
.fd .n{font:500 12px var(--mono);color:var(--dim)}
.fd:hover{background:var(--hov);color:var(--fg)}
.fd[aria-current=true]{color:var(--acc);font-weight:600;background:var(--sel)}
.qs{padding:4px 0 10px;background:var(--sel)}
.qs button{display:block;width:100%;text-align:left;padding:6px 18px 6px 30px;font-size:14px;line-height:1.35;color:var(--fg2);border-left:2px solid transparent;margin-left:18px;width:calc(100% - 18px)}
.qs button:hover{color:var(--fg)}
.qs button[aria-current=true]{color:var(--acc);border-left-color:var(--acc)}
.navlink{font-size:14px;margin-top:16px}
.fr .q{display:block;font:600 16.5px/1.3 var(--text);color:var(--fg)}
.fr .a{display:block;font-size:14.5px;color:var(--fg2);margin-top:2px;max-width:70ch}
.fr .src{font:500 12px var(--mono);color:var(--dim);text-align:right}
.fr:hover .q{color:var(--acc)}
@media (max-width:860px){.fr{grid-template-columns:1fr}.fr .src{text-align:left}.vbar .vs{font-size:0;padding:0 6px}.vbar .vs b{font-size:15px;margin:0}}
'''
js=r'''
const VS=['where it’s landing','partly right','still open','losing'];
SITE.BLOB=u=>[u.q,u.a,u.p,...u.pos.map(p=>[p.f,p.d,p.who,p.w.join(' '),p.ev].join(' '))].join(' ');
SITE.SAY=(it,u,q)=>q?`So you want to understand “${esc(q)}”?`:!it?'So you want to understand…':`So you want to understand <b>${esc(it.n)}</b>?`;
const vp=v=>`<span class="vp" style="--c:var(--V${v})">${VS[v]}</span>`;
const lost=u=>u.pos.some(p=>p.s&&p.v===3);
const sch=w=>'https://scholar.google.com/scholar?q='+encodeURIComponent(w);
SITE.ROW=(u,Q)=>`<span class="p1">${hl(u.q,Q)}</span><span class="pc">${u.pos.length} positions</span>`;
SITE.COPY=u=>u.q+' '+u.a;
SITE.HEAD=it=>`<p class="lead clamp" onclick="this.classList.toggle('open')" title="Click to read all">${esc(SITE.LAND[it.id])}</p>`;
const LBL=f=>{const i=f.indexOf('. ');return i>0&&i<70?[f.slice(0,i),f.slice(i+2)]:['',f]};
SITE.DETAIL=(u,Q)=>`<p class="m">${esc(ITEMS[u.it].n)}</p><h3>${hl(u.q,Q)}</h3>
 <div class="land"><span class="lb">Where it’s landing</span><p>${hl(u.a,Q)}${cpb(u.q+' '+u.a)}</p></div>
 <p class="pzh">${u.pos.length} positions <span>· tap one for who holds it and what to read</span></p>
 <div class="pz">${u.pos.map(p=>{const [l,r]=LBL(p.f);const open=Q&&fold([p.d,p.who,p.w.join(' '),p.ev].join(' ')).includes(Q);
  return `<details class="pcd" style="--c:var(--V${p.v})"${open?' open':''}><summary><span class="top"><span class="vp" style="--c:var(--V${p.v})">${VS[p.v]}</span>${p.s?'<span class="ss">the version most people know</span>':''}</span><span class="pt">${l?`<b>${hl(l,Q)}.</b> `:''}${hl(r,Q)}</span><span class="pm" aria-hidden="true"></span></summary>
  <div class="more">${p.d?`<p class="ds">${hl(p.d,Q)}</p>`:''}${p.who?`<p class="who"><span>Held by</span>${hl(p.who,Q)}</p>`:''}${p.w.length?`<p class="who"><span>Read</span></p><ul>${p.w.map(w=>`<li><a class="lk" href="${sch(w)}" target="_blank" rel="noopener">${hl(w,Q)}</a></li>`).join('')}</ul>`:''}${p.ev?`<p class="who"><span>The evidence</span></p><p class="ds">${hl(p.ev,Q)}</p>`:''}</div></details>`}).join('')}</div>
 ${u.p?`<details class="bg"><summary>Background: why this is a fight</summary><p>${hl(u.p,Q)}</p></details>`:''}`;
let SG=0,LASTC=null;
const SBR=c=>{const {cur,sel,Q}=c;LASTC=c;if(cur)SG=cur.g.gi;
 const segs=`<div class="segs">${SITE.tree.map(g=>`<button data-sg="${g.gi}" aria-pressed="${!Q&&g.gi===SG}" title="${esc(g.n)}"><span class="ic">${esc(g.i||'')}</span></button>`).join('')}</div>`;
 const fld=it=>{const L=(BY[it.id]||[]).filter(u=>!Q||u._f.includes(Q));if(Q&&!L.length)return'';const on=!Q&&cur===it;
  return `<button class="fd" data-id="${it.id}" aria-current="${on}"><span>${hl(it.n,Q)}</span><span class="n">${L.length}</span></button>`};
 const body=Q?SITE.tree.map(g=>{const h=g.items.map(fld).join('');return h?`<p class="gl">${esc(g.n)}</p>${h}`:''}).join(''):`<p class="gl">${esc(SITE.tree[SG].n)}</p>`+SITE.tree[SG].items.map(fld).join('');
 return `<button class="nclose" onclick="document.body.classList.remove('idx')">✕ Close index</button><button class="sbh" data-home aria-current="${!cur&&!Q}">Overview</button>${Q?'':segs}<div class="fl">${body}</div>`};
SITE.TREE=SBR;
document.addEventListener('click',e=>{const b=e.target.closest('[data-sg]');if(!b)return;e.stopPropagation();SG=+b.dataset.sg;if(LASTC)document.querySelector('nav').innerHTML=SBR(LASTC)},true);
SITE.FEATURE=()=>{const T=[0,0,0,0];SITE.units.forEach(u=>u.pos.forEach(p=>T[p.v]++));const N=T.reduce((a,b)=>a+b,0);
 const L=SITE.units.filter(lost);const seen=new Set(),one=[];SITE.units.forEach(u=>{if(!seen.has(u.it)){seen.add(u.it);one.push(u)}});
 return `<h3>All ${N} positions, by verdict</h3><div class="vbar">${T.map((n,i)=>`<span class="vs" style="--c:var(--V${i});flex:${n}" title="${n} ${VS[i]}"><b>${n}</b>${VS[i]}</span>`).join('')}</div>
 <p class="vnote">${SITE.units.length} questions across ${Object.keys(ITEMS).length} fields. On ${L.length} of them, the version most people know is the one losing.</p>
 <h3>One big fight from every field</h3><div class="feat">${one.map(u=>`<button class="fr" data-jump="${u.ix}"><span><span class="q">${esc(u.q)}</span></span><span class="src">${esc(ITEMS[u.it].n)}</span></button>`).join('')}</div>`};
'''
page4('understanding','So you want to understand…','family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400',theme,site,js)
