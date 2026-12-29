"""Writes the three dashboard pages. The numbers live in data.js (see src/export.py)."""
import sys; sys.path.insert(0, 'site'); from head import page
MARK = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#2a2723"/><rect x="6" y="9" width="20" height="14" rx="2.500" fill="#f3ebdd"/><path d="M7 11l9 7 9-7" fill="none" stroke="#c2622d" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/></svg>'
P = dict(name='UpliftLab', url='https://qurban-data.github.io/upliftlab/', mark=MARK,
    desc='Causal machine learning on a real randomised email test with 64,000 customers.',
    tokens='--bg:#f1e8d9;--rail:#e6dac6;--card:#fffdf9;--ink:#2a2723;--mid:#6b6358;--line:#ebe3d5;--a:#0b76a0;--b:#c2622d',
    foot='Data: MineThatData email test, K. Hillstrom (2008). Customers were assigned at random, and results are visits within two weeks. Gurban Rajabov, 2026.',
    tabs=[('index.html', 'Test results', 'Email test results', 'og-1.png'), ('customers.html', 'Customers', 'Who responds to which email', 'og-2.png'), ('planner.html', 'Planner', 'Campaign planner', 'og-3.png')])

CSS1 = '''.res{grid-template-columns:repeat(6,minmax(0,1fr));grid-template-rows:330px 144px}.res>*{grid-column:span 2}.res>:nth-child(4){grid-column:span 4}.arm{display:grid;grid-template-columns:1fr auto;align-items:start;margin-bottom:12px}.arm h2{margin:0 0 6px;font-size:16px}.arm .big{font-size:50px}.arm svg{width:84px;height:62px}.arm .cap{display:block;margin-top:4px}'''
ENV = lambda c, on: f'<svg viewBox="0 0 84 62" aria-hidden="true">' + (f'<g transform="rotate(-5 42 31)"><rect x="8" y="9" width="68" height="46" rx="6" fill="{c}"/><path d="M11 13l31 23 31-23" fill="none" stroke="#fffdf9" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>' if on else '<rect x="8" y="9" width="68" height="46" rx="6" fill="none" stroke="#b5ab9b" stroke-width="3" stroke-dasharray="6 6"/><path d="M11 13l31 23 31-23" fill="none" stroke="#b5ab9b" stroke-width="3" stroke-dasharray="6 6"/>') + '</svg>'
arm = lambda k, name, c, on: f'<section class="card"><div class="arm"><div><h2>{name}</h2><p class="big" style="color:{c}" id="n{k}"></p><span class="cap">visited the shop</span></div>{ENV(c, on)}</div><div class="fill" id="p{k}"></div></section>'
B1 = f'''<h1>One email won. Personalising it added almost nothing.</h1>
<div class="grid res">
{arm(0, 'No email', '#6b6358', 0)}{arm(2, 'Women’s email', 'var(--b)', 1)}{arm(1, 'Men’s email', 'var(--a)', 1)}
<section class="card"><h2>What personalising adds <small>extra visits per 1,000 customers, against the men’s email for all</small></h2><div class="fill" id="ci"></div></section>
<section class="card"><h2>Spend per customer</h2><div class="fill" id="sp"></div></section>
</div>'''
S1 = r'''const C=['#9b9184',A,B];
[0,2,1].forEach(k=>{const v=D.arm_visit[k]*100;$('#n'+k).textContent=v.toFixed(1)+'%';
 chart('#p'+k,(w,h)=>{const n=w>430?25:20,R=100/n,cw=w/n,ch=h/R,s=Math.min(cw/15,ch/27);let o='';
  for(let i=0;i<100;i++){const f=Math.max(0,Math.min(1,v-i)),x=(i%n)*cw+cw/2,y=Math.floor(i/n)*ch+ch/2,g='<circle cy="-8.500" r="4"/><path d="M-5.500 11V2a5.500 5.500 0 0 1 11 0v9z"/>';
   o+=`<g transform="translate(${r1(x)} ${r1(y)}) scale(${s.toFixed(3)})"><g fill="#e9e0d1">${g}</g>${f?`<g fill="${C[k]}"${f<1?` style="clip-path:inset(0 ${Math.round((1-f)*100)}% 0 0)"`:''}>${g}</g>`:''}</g>`}
  return`<g data-t="${v.toFixed(1)} of every 100 customers visited\n${nf(D.arm_n[k])} customers in this group">${o}<rect width="${w}" height="${h}" fill="transparent"/></g>`},v.toFixed(1)+' of 100 customers visited')});
chart('#ci',(w,h)=>{const p=D.personal_vs_mens,X=scale(-10,20,14,w-14),y=h/2-6;let s='';for(const v of[-10,-5,0,5,10,15,20])s+=`<line x1="${X(v)}" x2="${X(v)}" y1="4" y2="${h-22}" stroke="${v?LINE:INK}" stroke-width="${v?1:2}"/>`+T(X(v),h-4,(v>0?'+':'')+v,`text-anchor="middle"${v?'':' class="v"'}`);
 return s+`<rect x="${X(p.lo)}" y="${y-13}" width="${X(p.hi)-X(p.lo)}" height="26" rx="13" fill="#9cc7d8" data-t="95% interval: ${p.lo.toFixed(1)} to +${p.hi.toFixed(1)}"/>`+D.personal_vs_mens.runs.map(r=>`<circle cx="${X(r)}" cy="${y}" r="3.500" fill="${A}" opacity=".45"/>`).join('')+`<circle cx="${X(p.per_1000)}" cy="${y}" r="9" fill="${A}" stroke="#fff" stroke-width="3"/>`+T(X(p.hi)+14,y+6,'+'+p.per_1000.toFixed(1),'class="xl"')+(w>500?T(X(p.hi)+56,y+5,'the interval includes zero'):'')},'Interval for the gain from personalising');
chart('#sp',(w,h)=>[0,2,1].map((k,i)=>{const v=D.arm_spend[k],y=(i+.5)*h/3,W=w-110-50;return T(0,y+5,['No email','Men’s email','Women’s email'][k])+`<rect x="110" y="${y-9}" width="${W*v/1.43}" height="18" rx="5" fill="${C[k]}"/>`+T(110+W*v/1.43+8,y+5,'$'+v.toFixed(2),'class="v"')}).join(''),'Average spend per customer');'''

CSS2 = '''.cus{grid-template-columns:minmax(0,1.250fr) minmax(0,1fr) minmax(0,1fr);grid-template-rows:237px 237px}.cus>:first-child{grid-row:1/3}'''
B2 = '''<h1>The women’s email is wasted on men’s-only buyers</h1>
<div class="grid cus">
<section class="card"><h2>By past purchases <small>extra visits per 100 customers</small></h2><div class="fill" id="g0"></div><div class="key"><span><i style="background:var(--a)"></i>Men’s email</span><span><i style="background:var(--b)"></i>Women’s email</span><span><i style="background:#ddd3c2"></i>95% interval</span></div></section>
<section class="card"><h2>Last order</h2><div class="fill" id="g1"></div></section>
<section class="card"><h2>Spent last year</h2><div class="fill" id="g2"></div></section>
<section class="card"><h2>Channel</h2><div class="fill" id="g3"></div></section>
<section class="card"><h2>Area</h2><div class="fill" id="g4"></div></section>
</div>'''
S2 = r'''const G=['Past purchases','Last order','Spent last year','Channel','Area'];
G.forEach((g,j)=>chart('#g'+j,(w,h)=>{const R=D.cells.filter(c=>c.group===g),Y=scale(0,j?12:18,h-(j?24:46),6),cw=(w-24)/3,bw=Math.min(cw*.36,j?30:58);let s='';
 for(const v of j?[0,5,10]:[0,5,10,15])s+=`<line x1="22" x2="${w}" y1="${Y(v)}" y2="${Y(v)}" stroke="${v?LINE:'#b5ab9b'}"/>`+T(15,Y(v)+4,v,'text-anchor="end"');
 R.forEach((c,i)=>{const x=24+cw*(i+.5);[['mens',A,-1,'Men’s email'],['womens',B,1,'Women’s email']].forEach(([k,col,d,n])=>{const v=c[k],e=1.96*c[k+'_se'],l=x+(d<0?-bw-2:2),y=Y(v),r=Math.min(5,Y(0)-y);
  s+=`<g data-t="${n}, ${c.name}\n+${v.toFixed(1)} visits per 100 (95%: ${(v-e).toFixed(1)} to ${(v+e).toFixed(1)})\n${nf(c.n)} customers"><path d="M${l} ${Y(0)}V${y+r}q0 ${-r} ${r} ${-r}H${l+bw-r}q${r} 0 ${r} ${r}V${Y(0)}z" fill="${col}"/><line x1="${l+bw/2}" x2="${l+bw/2}" y1="${Y(v+e)}" y2="${Y(Math.max(0,v-e))}" stroke="#ddd3c2" stroke-width="${j?4:6}" stroke-linecap="round" style="mix-blend-mode:normal"/><circle cx="${l+bw/2}" cy="${y}" r="${j?3:4}" fill="${INK}"/></g>`;
  if(!j)s+=T(l+bw/2,Y(v+e)-9,'+'+v.toFixed(1),'text-anchor="middle" class="xl"')});
  const nm=c.name.replace(' months ago',' mo').replace(' or more','+').replace('Under ','< ');s+=T(x,h-(j?5:24),nm,'text-anchor="middle" class="v"')+(j?'':T(x,h-6,nf(c.n)+' people','text-anchor="middle"'))});return s},'Extra visits by '+g.toLowerCase()));'''

CSS3 = '''.pla{grid-template-columns:minmax(0,1fr) 440px;height:488px}.left{display:grid;gap:14px;grid-template-rows:repeat(3,1fr)}.seg{display:grid;grid-template-columns:150px minmax(0,1fr);gap:18px;align-items:center}.seg h2{font-size:18px;margin:0 0 2px}.opt{height:100%;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.opt button{font:600 14px/1.2 Schibsted,system-ui,sans-serif;color:var(--mid);background:#f7f1e6;border:2px solid transparent;border-radius:12px;padding:10px 6px;cursor:pointer;display:grid;justify-items:center;align-content:center;gap:8px}.opt button:hover{background:#f1e8d9}.opt button svg{width:74px;height:55px}.opt button b{font-size:15px;color:var(--ink)}.opt [aria-pressed=true]{border-color:var(--ink);background:var(--card);color:var(--ink)}.nums{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-bottom:10px}.nums .big{font-size:36px}.quick{margin-top:10px}@media(max-width:820px){.seg{grid-template-columns:1fr;gap:10px}#all{min-height:260px}.opt button svg{width:56px;height:42px}.nums .big{font-size:28px}}'''
B3 = '''<h1>Plan the campaign: who gets which email?</h1>
<div class="grid pla">
<div class="left" id="segs"></div>
<section class="card"><div class="nums" aria-live="polite"><div><p class="big" id="r1"></p><span class="cap">extra visits</span></div><div><p class="big" id="r2"></p><span class="cap">emails sent</span></div><div><p class="big a" id="r3"></p><span class="cap">visits per 1,000 emails</span></div></div><h2>Your plan against all 27 plans <small>click a dot to load it</small></h2><div class="fill" id="all"></div><div class="row quick" id="quick"></div></section>
</div>'''
S3 = 'const ENV=' + repr([ENV('', 0), ENV('#0b76a0', 1), ENV('#c2622d', 1)]) + r''';
const S=D.segments,eff=(i,k)=>k?S[i][k===1?'mens':'womens']/100*S[i].customers:0;let pick=[1,2,1];
const total=p=>({v:p.reduce((s,k,i)=>s+eff(i,k),0),m:p.reduce((s,k,i)=>s+(k?S[i].customers:0),0)});
const NM=['No email','Men’s','Women’s'],title=['Men’s buyers','Women’s buyers','Bought both'];
$('#segs').innerHTML=S.map((s,i)=>`<section class="card"><div class="seg" style="flex:1"><div><h2>${title[i]}</h2><span class="cap">${nf(s.customers)} customers${i?'':'<br><br>+ is extra visits per 100'}</span></div><div class="opt">${[0,1,2].map(k=>`<button type="button" data-i="${i}" data-k="${k}">${ENV[k]}<span>${NM[k]} <b>${k?'+'+(k===1?s.mens:s.womens).toFixed(1):''}</b></span></button>`).join('')}</div></div></section>`).join('');
const ALL=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)ALL.push([a,b,c]);
chart('#all',(w,h)=>{const X=scale(0,66000,50,w-12),Y=scale(0,5600,h-24,8);let s='';for(const v of[0,2000,4000])s+=`<line x1="40" x2="${w-8}" y1="${Y(v)}" y2="${Y(v)}" stroke="${LINE}"/>`+T(36,Y(v)+4,v?v/1000+'k':0,'text-anchor="end"');for(const v of[20000,40000,60000])s+=T(X(v),h-4,v/1000+'k','text-anchor="middle"');s+=T(56,18,'extra visits')+T(X(3000),h-4,'emails');
 const best=ALL.map(p=>({p,...total(p)})).filter(q=>!ALL.some(o=>{const t=total(o);return t.v>q.v+.1&&t.m<=q.m})).sort((a,b)=>a.m-b.m);
 s+=`<polyline points="${best.map(q=>X(q.m)+','+Y(q.v)).join(' ')}" fill="none" stroke="#9cc7d8" stroke-width="3"/>`;
 const dot=(p,on)=>{const t=total(p);return`<circle cx="${X(t.m)}" cy="${Y(t.v)}" r="${on?11:7}" fill="${on?B:'#b5ab9b'}" fill-opacity="${on?1:.7}" stroke="#fff" stroke-width="${on?3.500:1.500}" style="cursor:pointer" data-p="${p}" data-t="${title.map((n,i)=>n+': '+NM[p[i]].toLowerCase()).join('\n')}\n${nf(t.v)} extra visits, ${nf(t.m)} emails"/>`};
 return s+ALL.map(p=>dot(p,0)).join('')+dot(pick,1)},'All 27 plans by emails sent and extra visits');
function show(){const t=total(pick);$('#r1').textContent=nf(t.v);$('#r2').textContent=nf(t.m);$('#r3').textContent=t.m?Math.round(t.v/t.m*1000):0;document.querySelectorAll('.opt button').forEach(b=>b.setAttribute('aria-pressed',pick[b.dataset.i]==b.dataset.k));document.querySelectorAll('#quick button').forEach((b,i)=>b.setAttribute('aria-pressed',Q[i][1].join()===pick.join()));redraw()}
$('#segs').onclick=e=>{const b=e.target.closest('button');if(b){pick[b.dataset.i]=+b.dataset.k;show()}};
$('#all').onclick=e=>{const p=e.target.dataset?.p;if(p){pick=p.split(',').map(Number);show()}};
const Q=[['Men’s to all',[1,1,1]],['Women’s to all',[2,2,2]],['Women’s, skip men’s-only',[0,2,2]]];pills('#quick',Q.map(q=>q[0]),i=>{pick=[...Q[i][1]];show()},-1);show();'''
for i, (c, b, s) in enumerate(((CSS1, B1, S1), (CSS2, B2, S2), (CSS3, B3, S3))):
    open(P['tabs'][i][0], 'w').write(page({**P, 'css': c}, i, b, s))
# Same first page under its own address, so link previews are not served from an old cache.
open('results.html', 'w').write(open('index.html').read().replace(f'content="{P["url"]}"', f'content="{P["url"]}results.html"', 1))
