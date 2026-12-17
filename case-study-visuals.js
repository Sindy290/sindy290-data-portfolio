(function(){
'use strict';
const root=document.querySelector('#decision-analysis');
if(!root)return;
const kind=document.currentScript&&document.currentScript.dataset.project;
const ns='http://www.w3.org/2000/svg';
const color='#4389d4',accent='#86dfcd',grid='#3c4b60',ink='#e5eff7',muted='#adbed0';
const S=(tag,attrs={},parent)=>{const e=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(parent)parent.appendChild(e);return e};
const T=(p,x,y,t,attrs={})=>{const e=S('text',{x,y,fill:ink,'font-size':13,...attrs},p);e.textContent=String(t);return e};
const line=(p,x1,y1,x2,y2,attrs={})=>S('line',{x1,y1,x2,y2,stroke:grid,'stroke-width':1,...attrs},p);
const fmt=(n,dp=0)=>Number(n).toLocaleString('en-ZA',{maximumFractionDigits:dp,minimumFractionDigits:dp});
const E=(tag,attrs={},parent)=>{const e=document.createElement(tag);for(const [k,v] of Object.entries(attrs)){if(k==='text')e.textContent=v;else e.setAttribute(k,v)}if(parent)parent.appendChild(e);return e};
const csv=async f=>{let res=await fetch(f);if(!res.ok)throw Error('Failed to load '+f);let t=await res.text();let lines=t.replace(/\r/g,'').trim().split('\n');let head=lines.shift().split(',');return lines.filter(Boolean).map(s=>Object.fromEntries(s.split(',').map((v,i)=>[head[i],v])))};
const box=E('figure',{class:'story-viz','aria-label':'Data-driven business performance chart'},null);
const title=E('h3',{class:'story-viz-title'},box);
const subtitle=E('p',{class:'story-viz-subtitle'},box);
const viewport=E('div',{class:'story-viz-viewport'},box);
const note=E('figcaption',{class:'story-viz-caption'},box);
const axes=(svg,W,H,L=64,R=24,U=36,B=65,max=100,ticks=4,label=n=>fmt(n))=>{
let h=H-U-B,w=W-L-R;
for(let i=0;i<=ticks;i++){let y=U+h-(i*h/ticks);line(svg,L,y,W-R,y);T(svg,L-10,y+4,label(max*i/ticks),{'text-anchor':'end',fill:muted,'font-size':12})}
return {L,R,U,B,w,h,x:i=>L+i*w,y:v=>U+h-v/max*h}
};
const make=(w=920,h=360)=>{viewport.replaceChildren();const svg=S('svg',{viewBox:'0 0 '+w+' '+h,role:'img',preserveAspectRatio:'xMidYMid meet',class:'story-svg'},null);viewport.appendChild(svg);return svg};
const labelLines=(svg,x,y,s)=>{let txt=S('text',{x,y,fill:ink,'font-size':12,'text-anchor':'middle'},svg);let words=String(s).split(' ');if(s.length>17){let mid=Math.ceil(words.length/2);for(let [i,z] of [words.slice(0,mid).join(' '),words.slice(mid).join(' ')].entries()){let t=S('tspan',{x,dy:i?'15':'0'},txt);t.textContent=z}}else txt.textContent=s};
const bars=(items,max,unit,highlight=-1,overlay)=>{let W=940,H=400,L=74,R=overlay?74:24,U=40,B=95,svg=make(W,H),a=axes(svg,W,H,L,R,U,B,max,4,unit);let step=a.w/items.length,bw=Math.min(75,step*.57),cumul=0,total=items.reduce((s,d)=>s+d.v,0),pts=[];
items.forEach((d,i)=>{let x=a.L+step*(i+.5);let y=a.y(d.v);S('rect',{x:x-bw/2,y,width:bw,height:a.U+a.h-y,rx:4,fill:i===highlight?accent:color},svg);T(svg,x,y-10,d.label,{'text-anchor':'middle','font-size':12,'font-weight':700});labelLines(svg,x,H-B+22,d.name);cumul+=d.v;pts.push([x,a.U+a.h*(1-cumul/total)]);});
if(overlay){for(let i=0;i<=4;i++){let v=i*25,y=a.U+a.h*(1-v/100);T(svg,W-R+12,y+4,v+'%',{fill:muted,'font-size':12})}S('polyline',{points:pts.map(p=>p.join(',')).join(' '),fill:'none',stroke:'#ffca78','stroke-width':3},svg);pts.forEach((p,i)=>{S('circle',{cx:p[0],cy:p[1],r:5,fill:'#ffca78'},svg);T(svg,p[0]+9,p[1]-9,fmt(items.slice(0,i+1).reduce((z,d)=>z+d.v,0)/total*100,1)+'%',{'font-size':11,fill:'#ffca78'})})}
};
const scatter=(pts)=>{let W=940,H=400,svg=make(W,H),L=90,R=35,U=38,B=80,w=W-L-R,h=H-U-B;
for(let i=0;i<=4;i++){let x=L+i*w/4,y=U+h-i*h/4;line(svg,L,y,W-R,y);line(svg,x,U,x,U+h);T(svg,L-10,y+4,'R'+fmt(i*750),{'text-anchor':'end',fill:muted,'font-size':12});T(svg,x,U+h+26,fmt(78+i*2.5,1)+'%',{'text-anchor':'middle',fill:muted,'font-size':12})}
const x=v=>L+(v-78)/10*w,y=v=>U+h-v/3000*h;
pts.forEach((p,i)=>{let xx=x(p.on),yy=y(p.v);S('circle',{cx:xx,cy:yy,r:Math.sqrt(p.n)*.75,fill:i===3?accent:color,opacity:.85,stroke:'#dff7f0','stroke-width':1.5},svg);T(svg,xx+18,yy-18,p.short,{'font-size':13,'font-weight':700});T(svg,xx+18,yy-3,'R'+fmt(p.v),{'font-size':12,fill:muted})});T(svg,W/2,H-12,'On-time delivery rate (%)',{'text-anchor':'middle',fill:ink});T(svg,18,20,'Trip contribution (ZAR)',{fill:ink});
};
const stacked=(groups)=>{let W=940,H=410,svg=make(W,H),max=Math.ceil(Math.max(...groups.map(d=>d.paid+d.unpaid))/2000000)*2000000,a=axes(svg,W,H,90,30,35,92,max,4,v=>'R'+fmt(v/1e6,1)+'m'),step=a.w/groups.length,bw=120;
groups.forEach((d,i)=>{let x=a.L+step*(i+.5),bottom=a.U+a.h,hu=d.unpaid/max*a.h,hp=d.paid/max*a.h;S('rect',{x:x-bw/2,y:bottom-hp,width:bw,height:hp,fill:color},svg);S('rect',{x:x-bw/2,y:bottom-hp-hu,width:bw,height:hu,fill:i===0?accent:'#e8b86d'},svg);T(svg,x,bottom-hp-hu-12,'R'+fmt((d.paid+d.unpaid)/1e6,2)+'m',{'text-anchor':'middle','font-size':13,'font-weight':700});T(svg,x,H-54,d.band,{'text-anchor':'middle','font-size':13});T(svg,x,H-35,fmt(100*d.unpaid/(d.unpaid+d.paid),1)+'% unpaid',{'text-anchor':'middle',fill:muted,'font-size':12})});
};
const chartLines=(series,opts={})=>{let W=960,H=410,L=78,R=34,U=36,B=66,svg=make(W,H),all=series.flatMap(s=>s.values.map(d=>d.v)),min=opts.min??Math.min(0,...all),max=opts.max??Math.max(...all)*1.06,range=max-min,w=W-L-R,h=H-U-B;
for(let i=0;i<=4;i++){let y=U+h-i*h/4;line(svg,L,y,W-R,y);T(svg,L-10,y+4,opts.currency?'R'+fmt((min+range*i/4)/1e6,1)+'m':fmt(min+range*i/4,0)+'%',{'text-anchor':'end',fill:muted,'font-size':12})}
let n=series[0].values.length;[0,.25,.5,.75,1].forEach(fr=>{let i=Math.min(n-1,Math.round(fr*(n-1))),x=L+fr*w;T(svg,x,H-34,series[0].values[i].name,{'text-anchor':'middle',fill:muted,'font-size':12})});
const palette=[accent,color,'#e7b877','#ab9fe8'];
series.forEach((s,k)=>{const pts=s.values.map((d,i)=>[L+i*w/(n-1),U+h-(d.v-min)/range*h]);S('polyline',{points:pts.map(p=>p.join(',')).join(' '),fill:'none',stroke:palette[k], 'stroke-width':k===0?3.2:2.4,'stroke-linejoin':'round'},svg);});
const legend=E('div',{class:'viz-legend'},box);series.forEach((s,i)=>{let chip=E('span',{class:'viz-legend-chip'},legend);let sw=E('i',{},chip);sw.style.background=palette[i];chip.append(document.createTextNode(s.name))});
};
const combo=(months,actual,target)=>{let W=960,H=410,L=78,R=35,U=42,B=72,svg=make(W,H),mx=Math.ceil(Math.max(...actual,...target)/250000)*250000,a=axes(svg,W,H,L,R,U,B,mx,4,v=>'R'+fmt(v/1e6,1)+'m'),step=a.w/12,pts=[];
months.forEach((m,i)=>{let x=a.L+step*(i+.5),y=a.y(actual[i]),height=a.U+a.h-y;S('rect',{x:x-step*.32,y,width:step*.64,height,rx:3,fill:actual[i]<target[i]?color:accent},svg);pts.push([x,a.y(target[i])]);T(svg,x,H-B+25,m,{'text-anchor':'middle',fill:muted,'font-size':12})});S('polyline',{points:pts.map(p=>p.join(',')).join(' '),stroke:'#f4c978','stroke-width':3,fill:'none'},svg);pts.forEach(p=>S('circle',{cx:p[0],cy:p[1],r:3,fill:'#f4c978'},svg));
};
const grouped=(groups)=>{let W=920,H=400,L=75,R=30,U=38,B=82,svg=make(W,H),mx=12000,a=axes(svg,W,H,L,R,U,B,mx,4,v=>fmt(v)+' MWh'),step=a.w/groups.length,bw=48;
groups.forEach((d,i)=>{let x=a.L+step*(i+.5);[[d.expected,-bw-4,color],[d.actual,4,accent]].forEach(([v,offset,col])=>{let y=a.y(v);S('rect',{x:x+offset,y,width:bw,height:a.U+a.h-y,rx:4,fill:col},svg)});labelLines(svg,x,H-B+25,d.name);T(svg,x,a.y(d.expected)-12,fmt(d.actual/d.expected*100,1)+'% attained',{'text-anchor':'middle','font-size':12})});
};
function set(t,sub,cap){title.textContent=t;subtitle.textContent=sub;note.textContent=cap}

/* Python + SQL is the primary calculation layer; existing client-side charts remain as a fallback. */
async function renderPythonSqlCharts(){
  let res;
  try {res=await fetch('chart-data.json',{cache:'no-cache'});}catch(e){return false;}
  if(!res.ok)return false;
  let data;
  try{data=await res.json();}catch(e){return false;}
  if(data.project!==kind)return false;
  switch(kind){
    case 'manufacturing-intelligence':{
      set('Production quality — Pareto of off-specification batches',
      'Exact off-specification batch counts from SQL; amber line: cumulative share.',
      'Calculated by Python and SQLite from moisture specifications and 1,200 synthetic batches. Off-specification is not automatically rejected material.');
      const max=Math.ceil(Math.max(...data.items.map(d=>d.v))*1.2/10)*10;
      bars(data.items,max,n=>fmt(n),0,true);break;
    }
    case 'truck-fleet-analytics':
      set('Route profitability vs delivery reliability',
      'Each simulated route is a bubble, sized by number of trips.',
      'SQL calculates on-time delivery and average contribution per trip; fixed overhead, depreciation and tax are excluded.');
      scatter(data.points);break;
    case 'financial-analytics':
      set('Loan instalments — paid vs unpaid by credit-score band',
      'Stacked amounts: blue is paid; teal / amber is unpaid.',
      'SQL joins synthetic repayments, loans and customers. Unpaid scheduled instalments are not outstanding principal.');
      stacked(data.groups);break;
    case 'investment-analytics':
      set('Portfolio growth over time',
      'Python compounds SQLite portfolio daily returns, compared with a synthetic benchmark.',
      'Assumes daily rebalancing to constant asset weights. Figures exclude transaction costs and tax and are not forecasts.');
      chartLines(data.series);break;
    case 'hospitality-analytics':
      set('Monthly occupancy trend',
      'SQL calculates occupied room-nights divided by available room-nights.',
      'Monthly occupancy is calculated from the synthetic booking and room inventory records; cancelled stays are excluded.');
      chartLines(data.series,{min:0,max:100});break;
    case 'sales-intelligence':
      set('Actual monthly sales versus target',
      'Blue columns: sales revenue; amber line: target.',
      'SQL calculates monthly sales revenue after discounts and monthly target totals from synthetic records.');
      combo(data.months,data.actual,data.target);break;
    case 'energy-analytics':
      set('Solar generation — actual versus expected',
      'SQL aggregates simulated annual MWh by solar site.',
      'Expected versus actual MWh from original synthetic generation and equipment-site records.');
      grouped(data.groups);break;
    default: return false;
  }
  const old=root.querySelector('figure.visual-chart');
  if(old)old.replaceWith(box);else root.querySelector('h2')?.after(box);
  return true;
}

async function render(){
if(await renderPythonSqlCharts())return;
switch(kind){
case 'manufacturing-intelligence':
 set('Production quality — Pareto of off-specification batches','Bars: approximate off-spec batch counts by line; amber line: cumulative share.','Estimated counts are rounded from previously reported line rates and batch totals (Line 3: 408, Line 1: 399, Line 2: 393). For precise counts, recompute from original grade specifications.');bars([{name:'Line 3',v:78,label:'≈78'},{name:'Line 1',v:40,label:'≈40'},{name:'Line 2',v:31,label:'≈31'}],90,n=>fmt(n),0,true);break;
case 'truck-fleet-analytics':
 set('Route profitability vs delivery reliability','Each bubble is one simulated route; size indicates trip volume.','This compares route-level average trip contribution, not company net profit. Routes vary in distance and freight mix.');scatter([{short:'GQE–JHB',on:85.9,v:2783,n:453},{short:'GQE–CPT',on:83.7,v:1888,n:473},{short:'JHB–DUR',on:80.9,v:1155,n:423},{short:'GQE–EL',on:81.2,v:428,n:451}]);break;
case 'financial-analytics':{
 set('Loan instalments — paid vs unpaid by credit-score band','Stacked columns compare scheduled amounts. Teal/amber portions are unpaid; blue portions paid.','Based on synthetic loan, customer and repayment records. Unpaid instalments are not outstanding loan principal. This is not a validated credit-scoring model.');
 const [loans,customers,repays]=await Promise.all(['loans.csv','customers.csv','repayments.csv'].map(csv));
 const score=new Map(customers.map(c=>[c.customer_id,+c.credit_score])),lmap=new Map(loans.map(l=>[l.loan_id,l.customer_id]));let groups=[{band:'Lower',paid:0,unpaid:0},{band:'Middle',paid:0,unpaid:0},{band:'Higher',paid:0,unpaid:0}];
 repays.forEach(r=>{let v=score.get(lmap.get(r.loan_id)),i=v<580?0:v<700?1:2;if(!Number.isFinite(v))return;groups[i].paid+=+r.paid_zar;groups[i].unpaid+=+r.due_zar-(+r.paid_zar)});stacked(groups);break}
case 'investment-analytics':{
 set('Portfolio growth over time','Cumulative return (%) from synthetic daily asset prices, daily rebalanced constant-weight portfolios.','Synthetic returns exclude fees and taxes. Past simulated performance is not a forecast. The benchmark is included for comparison.');
 const [prices,holdings,bench,portfolios]=await Promise.all(['prices.csv','holdings.csv','benchmark.csv','portfolios.csv'].map(csv));let daily=new Map();prices.forEach(r=>{if(!daily.has(r.date))daily.set(r.date,new Map());daily.get(r.date).set(r.asset_id,+r.price_zar)});let dates=[...daily.keys()].sort(), weights=new Map();holdings.forEach(h=>{if(!weights.has(h.portfolio_id))weights.set(h.portfolio_id,[]);weights.get(h.portfolio_id).push([h.asset_id,+h.weight])});let series=portfolios.map(p=>({name:p.name,values:[],pid:p.portfolio_id,nav:1}));const bm=new Map(bench.map(x=>[x.date,+x.index_level]));let first=+bm.get(dates[0]);for(let i=1;i<dates.length;i++){let prev=daily.get(dates[i-1]),curr=daily.get(dates[i]);for(let s of series){let ret=weights.get(s.pid).reduce((sum,[id,w])=>sum+w*(curr.get(id)/prev.get(id)-1),0);s.nav*=1+ret;s.values.push({name:dates[i].slice(5),v:(s.nav-1)*100})}}series.push({name:'Benchmark',values:dates.slice(1).map(d=>({name:d.slice(5),v:(bm.get(d)/first-1)*100}))});chartLines(series);break}
case 'hospitality-analytics':{
 set('Monthly occupancy trend','Percentage of room-nights occupied by month.','Computed from actual synthetic booking records and 60 rooms per day. Cancellations are not counted as stayed room-nights.');
 let bookings=await csv('bookings.csv');let months=Array.from({length:12},(_,i)=>({name:new Date(2025,i,1).toLocaleString('en',{month:'short'}),v:0}));bookings.forEach(b=>{if(b.status==='Stayed')months[+b.date.slice(5,7)-1].v++});months.forEach((x,i)=>{let days=new Date(2025,i+1,0).getDate();x.v=100*x.v/(days*60)});chartLines([{name:'Occupancy',values:months}],{min:0,max:100});break}
case 'sales-intelligence':{
 set('Actual monthly sales versus target','Blue columns are sales revenue; amber line is monthly sales target.','Computed from synthetic sales, customer, product and regional target CSVs. Revenue excludes tax and is calculated from quantity, sold unit price and discount.');
 const [sales,targets]=await Promise.all(['sales.csv','targets.csv'].map(csv));let months=Array.from({length:12},(_,i)=>'2025-'+String(i+1).padStart(2,'0')),actual=months.map(()=>0),target=months.map(()=>0);
 sales.forEach(r=>{let i=months.indexOf(r.date.slice(0,7));if(i>=0)actual[i]+=+r.quantity*(+r.unit_price)*(1-Number(r.discount))});targets.forEach(r=>{let i=months.indexOf(r.month);if(i>=0)target[i]+=+r.target_zar});combo(months.map(s=>new Date(s+'-01').toLocaleString('en',{month:'short'})),actual,target);break}
case 'energy-analytics':
 set('Solar generation — actual versus expected','Blue: expected MWh · Teal: actual MWh · Labels: generation attainment.','Based on simulated annual site totals. The largest absolute shortfall is not necessarily the weakest capacity-adjusted site.');grouped([{name:'Karoo',expected:7668.44,actual:7087.217},{name:'Eastern Cape',expected:6221.26,actual:5773.359},{name:'Northern Cape',expected:10891.855,actual:10027.748}]);break;
default:return;
}
const old=root.querySelector('figure.visual-chart');if(old)old.replaceWith(box);else root.querySelector('h2')?.after(box);
}
render().catch(err=>{let failed=E('p',{class:'story-viz-fallback',text:'Chart data could not be loaded. The business findings and recommendations remain available below.'});root.querySelector('h2')?.after(failed);console.warn('Portfolio chart:',err)});
})();