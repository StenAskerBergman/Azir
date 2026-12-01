let vertical=false, includeShared=false;
const ixtRows=[
 ['Elemental engineering','qualify_field_crews elemental_engineering supply_field_crews'],
 ['External relations','terms_of_entry consult_kumangra'],
 ['Isolation','close_inner_routes reassert_isolation guard_the_cardinal_arcology'],
 ['Wardens','rally_the_wardens hold_the_inner_passes'],
 ['Yun Tal','convene_yun_tal hear_the_prefectures qiyana_challenge ratify_yun_tal_accord aid_the_prefectures'],
 ['Prefectures','muster_the_prefectures open_on_ixtals_terms supply_frontier_escorts'],
 ['Field logistics','supply_prefectural_columns']
];
function focusTree(tree){
 root=tree;
 const own=tree.members.filter(i=>!nodes[i].shared);
 const shown=includeShared||!own.length?tree.members:own;
 const byKey=new Map(shown.map(i=>[nodes[i].id,i]));
 const parents=new Map(), children=new Map(shown.map(i=>[i,[]]));
 for(const i of shown){
   const deps=[...new Set(nodes[i].requires.flat().map(key=>byKey.get(key)).filter(j=>j!==undefined))];
   parents.set(i,deps); deps.forEach(j=>children.get(j).push(i));
 }
 const stages=new Map(), pending=new Map(shown.map(i=>[i,parents.get(i).length]));
 const order=shown.filter(i=>!pending.get(i));
 for(const i of order){
   stages.set(i,Math.max(0,...parents.get(i).map(j=>stages.get(j)+1)));
   for(const j of children.get(i)){pending.set(j,pending.get(j)-1);if(!pending.get(j))order.push(j)}
 }
 const last=1+Math.max(0,...stages.values());
 for(const i of shown)if(!stages.has(i)){stages.set(i,last);order.push(i)}
 const bands=new Map(),names=new Map(), nativeX=new Map();
 const ixt=tree.name==='IXT_focus';
 if(ixt)ixtRows.forEach(([name])=>bands.set(name,[]));
 for(const i of order){
   const n=nodes[i],anchor=byKey.get(n.anchor),p=parents.get(i)[0];
   nativeX.set(i,(nativeX.get(anchor)||0)+(Number(n.layoutX)||0));
   const named=ixt&&ixtRows.find(([,ids])=>ids.split(' ').includes(n.id.replace(/^IXT_/,'')));
   const band=named?named[0]:names.get(p)||n.title;
   names.set(i,band);if(!bands.has(band))bands.set(band,[]);bands.get(band).push(i);
 }
 let row=0;const positions=new Map(),sections=[];
 for(const [name,list] of bands){
   if(!list.length)continue;
   const columns=new Map();
   for(const i of list){const c=stages.get(i);if(!columns.has(c))columns.set(c,[]);columns.get(c).push(i)}
   const count=Math.max(...[...columns.values()].map(col=>col.length));
   sections.push({name,row,count,color:colors[(sections.length)%colors.length]});
   for(const [c,col] of columns){
     col.sort((a,b)=>nativeX.get(a)-nativeX.get(b)||a-b);
     col.forEach((i,r)=>positions.set(i,{c,r:row+r,color:sections.at(-1).color}));
   }
   row+=count;
 }
 const maxCol=Math.max(0,...stages.values()), W=160,H=42, dx=195,dy=65;
 const left=vertical?24:147, top=vertical?92:82;
 const point=p=>({x:left+(vertical?p.r:p.c)*dx,y:top+(vertical?p.c:p.r)*(vertical?94:dy)});
 const w=Math.max(800,left+(vertical?row:maxCol+1)*dx),h=top+(vertical?(maxCol+1)*94:row*dy);
 el('graphTitle').textContent=ixt?'Ixtal focus tree':tree.name.replace(/_/g,' ');
 el('subtitle').textContent=shown.length+' of '+tree.members.length+' focuses · '+(vertical?'Follow each branch down the tree.':'Follow each branch from left to right.');
 el('coverage').textContent='Select a focus for its requirements, exclusions and rewards.';
 base(w,h,[]);board.classList.add('focusboard');
 const tools=el('focusTools');tools.hidden=false;tools.replaceChildren();
 button(tools,vertical?'Switch to route lanes →':'Switch to vertical tree ↓',()=>{vertical=!vertical;focusTree(tree)});
 if(own.length&&own.length<tree.members.length)button(tools,(includeShared?'Hide':'Show')+' shared focuses ('+(tree.members.length-own.length)+')',()=>{includeShared=!includeShared;focusTree(tree)});
 document.querySelector('.key').textContent='→ Prerequisite   ·   OR = any in group   ·   × Exclusive';
 document.querySelector('.foot span:last-child').textContent='Stage = prerequisite depth';
 const titleText=(x,y,t,cls='heading')=>shape('text',{x,y,class:cls},svg,t);
 if(!vertical){titleText(12,27,'BRANCH');for(let c=0;c<=maxCol;c++)titleText(left+c*dx,27,c?'TIER '+(c+1):'OPENING')}
 for(const sec of sections){
   const a=point({r:sec.row,c:0}),color=sec.color;
   const box=vertical?{x:a.x-12,y:44,width:sec.count*dx,height:h-44}:{x:0,y:a.y-32,width:w,height:sec.count*dy};
   shape('rect',{...box,fill:color,'fill-opacity':.045,stroke:'#354244','stroke-width':1});
   const x=vertical?a.x:12, y=vertical?61:a.y+4;
   const title=titleText(x,y,sec.name.length>21?sec.name.slice(0,20)+'…':sec.name,'bandLabel');title.style.fill=color;
   shape('title',{},title,sec.name);
 }
 const arcs=[];
 for(const [i,deps] of parents)for(const j of deps){
   const a=point(positions.get(j)),b=point(positions.get(i)),color=positions.get(i).color;
   let d;
   if(vertical){const u=a.x+W/2,v=b.x+W/2,m=b.y-42;d='M'+u+' '+(a.y+H/2)+' V'+m+' H'+v+' V'+(b.y-H/2)}
   else{const u=a.x+W,v=b.x-5,m=v-12;d='M'+u+' '+a.y+' H'+m+' V'+b.y+' H'+v;
     if(positions.get(i).c-positions.get(j).c>1){const rail=a.y-28;d='M'+u+' '+a.y+' h8 V'+rail+' H'+m+' V'+b.y+' H'+v}}
   const line=shape('path',{d,fill:'none',stroke:color,'stroke-width':2,'stroke-linejoin':'round',opacity:.8});
   const tip=vertical?'M'+(b.x+W/2-3)+' '+(b.y-H/2-5)+'l3 5 3 -5':'M'+(b.x-6)+' '+(b.y-3)+'l5 3 -5 3';
   shape('path',{d:tip,stroke:color,fill:'none'});arcs.push({line,i,j})
 }
 const conflicts=new Set();
 for(const i of shown)for(const key of nodes[i].excludes){
   const j=byKey.get(key),pair=[i,j].sort().join(':');if(j===undefined||conflicts.has(pair))continue;conflicts.add(pair);
   const a=point(positions.get(i)),b=point(positions.get(j));
   const x=a.x+W/2,y=a.y+H/2,u=b.x+W/2,v=b.y+H/2;
   const rail=Math.max(y,v)+6;
   shape('path',{d:'M'+x+' '+y+' V'+rail+' H'+u+' V'+v,stroke:'#dd8b82','stroke-dasharray':'3 4',fill:'none'});
 }
 for(const i of shown){
   const n=nodes[i],p=positions.get(i),{x,y}=point(p);
   const g=shape('g',{class:'station',tabindex:0,role:'button','aria-label':n.title},svg);
   shape('title',{},g,n.title+' · '+n.id);
   shape('rect',{x,y:y-H/2,width:W,height:H,rx:5,class:'plate',stroke:p.color,'stroke-opacity':.82},g);
   const art=data.icons[n.icon];
   if(art)shape('image',{href:art,x:x+4,y:y-18,width:35,height:36},g);
   const label=n.title===n.id?n.title.replaceAll('_',' '):n.title;
   const lines=words(label,art?18:22);
   const visible=lines.slice(0,3);
   visible.forEach((t,k)=>shape('text',{x:x+(art?43:8),y:y+4+(k-(visible.length-1)/2)*12,class:'focusName'},g,k===2&&lines.length>3?t+'…':t));
   const offMap=n.requires.flat().some(id=>!byKey.has(id));
   const badges=[offMap?'↗':'',n.requires.some(a=>a.length>1)?'OR':'',n.requires.length>1?'AND':'',n.excludes.length?'×':''].filter(Boolean).join(' · ');
   if(badges){const badge=shape('text',{x:x+W-6,y:y-16,'text-anchor':'end',class:'gateBadge'},g,badges);shape('title',{},badge,'Prerequisite groups and exclusions')}
   const highlight=active=>{for(const e of arcs)e.line.style.opacity=active?(e.i===i||e.j===i?'1':'.12'):''};
   g.onmouseenter=g.onfocus=()=>highlight(true);g.onmouseleave=g.onblur=()=>highlight(false);
   g.onclick=()=>inspect(i);g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();g.onclick()}}
 }
 board.scrollTo(0,0)
}
