from pathlib import Path
import json
D=Path(__file__).resolve().parent
r=json.loads((D/'growth.json').read_text())[-1]
for row in r['rounds']:
    for item in row['matches']:
        item[1]=next(i for i,n in enumerate(r['graph']) if n&((1<<row['old'])-1)==item[1] and i>=row['old'])
data=[r['graph'],[row['matches'] for row in r['rounds']]]
html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>How the Y grows</title>
<style>
body{margin:auto;max-width:800px;padding:18px;font:16px/1.45 system-ui;color:#153044;background:#f9faf7}
h1{font-size:clamp(24px,5vw,38px);line-height:1.15;margin:6px 0 12px}
p{margin:9px 0} .tag{font-size:13px;letter-spacing:.12em;color:#386552;font-weight:700}
button{background:white;border:1px solid #97a9ad;color:inherit;border-radius:8px;font:inherit;padding:7px 12px;cursor:pointer}
button[aria-pressed=true]{color:white;background:#193b4d}
nav{display:flex;gap:5px;flex-wrap:wrap;margin:10px 0}
canvas{width:100%;max-width:630px;display:block;margin:auto}#desc{min-height:3em}#detail{background:#eef2ed;padding:10px;border-radius:12px} .note{font-size:14px;color:#3f5963}
</style>
<div class="tag">CHECKPOINT 24</div><h1>How a Y grows into 26 vertices</h1>
<p>A chain follows edges without taking shortcuts. To close it, connect a vertex to both ends and to none of the interior vertices.</p>
<nav><button>16 · Start</button><button>19 · First round</button><button>26 · Second round</button><button>Points and lines</button></nav>
<p id="desc"></p><canvas width="1360" height="1150" aria-label="Graph with numbered vertices showing the selected stage"></canvas>
<div id="detail"><div id="explain"></div><nav id="choices"><button id="prev">Previous chain</button><button id="next">Next chain</button><button id="all">Show all edges</button></nav></div>
<p class="note">The rules used here forbid triangles and chains longer than the starting maximum. We choose the largest feasible equal-arm Y and reuse closing vertices whenever possible. The resulting graph still needs group relations to define the Bimonster.</p>
<script>
const [g,rows]=DATA,el=id=>document.getElementById(id),ctx=document.querySelector('canvas').getContext('2d'),tabs=[...document.querySelectorAll('body>nav button')];
let phase=1,k=0,show=true;
const pi=Math.PI,xy=(angle,r)=>[340+r*Math.cos(angle),291+r*Math.sin(angle)];
function draw(){
ctx.setTransform(2,0,0,2,0,0);ctx.clearRect(0,0,680,575);
tabs.forEach((b,i)=>b.setAttribute('aria-pressed',i===phase));
let n=[16,19,26,26][phase],pos=[[340,291]],paths=rows[phase-1]||[],p=show&&paths.length?paths[k][0]:[],z=p.length?paths[k][1]:-1;
el('choices').style.display=paths.length?'flex':'none';
el('desc').textContent=['Three arms have five vertices each. Any two tips are joined by a chain of 11 vertices through the center.','Three chains need closing. Each gets its own new vertex, shown in orange.','24 more chains need closing. They share seven new vertices, shown in orange.','The same graph can be arranged as 13 points on the left and 13 lines on the right. Each point lies on four lines.'][phase];
for(let i=1;i<16;i++)pos.push(xy(-pi/2+2*pi*Math.floor((i-1)/5)/3,50*((i-1)%5+1)));
for(let [i,deg] of [[16,-4],[17,236],[18,116]])pos[i]=xy(deg*pi/180,239);

if(phase===2){
// Place each new node in its own gap in the three-arm drawing.
[[-56,185],[-118,145],[174,191],[88,135],[-15,126],[206,141],[58,185]].forEach(([a,r],i)=>pos[19+i]=xy(a*pi/180,r))
}
let colors=[0],todo=[0];while(todo.length){let i=todo.pop();for(let j=0;j<26;j++)if((g[i]>>j&1)&&colors[j]===undefined){colors[j]=1-colors[i];todo.push(j)}}
if(phase===3){let tally=[0,0];for(let i=0;i<26;i++)pos[i]=[colors[i]?535:145,34+42*tally[colors[i]]++]}
function edge(i,j,col,w){
if(i<j)[i,j]=[j,i];ctx.strokeStyle=col;ctx.lineWidth=w;ctx.beginPath();ctx.moveTo(...pos[i]);
let [x,y]=pos[i],[u,v]=pos[j],dx=u-x,dy=v-y,len=Math.hypot(dx,dy),best=0,score=0;
if(phase!==3)for(let a of [0,45,-45,90,-90,140,-140]){
 let b=1000;
 for(let h=1;h<30;h++){let t=h/30,offset=2*t*(1-t)*a/len;
 for(let j0=0;j0<n;j0++)if(j0!==i&&j0!==j)b=Math.min(b,Math.hypot(x+dx*t-offset*dy-pos[j0][0],y+dy*t+offset*dx-pos[j0][1]))}
 if(b>score){best=a;score=b}if(b>21)break
}
ctx.quadraticCurveTo((x+u)/2-best*dy/len,(y+v)/2+best*dx/len,u,v);ctx.stroke()}
for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(g[i]>>j&1)edge(i,j,p.length?'#d0d9d9':'#93a6ae',1.8);
if(p.length){for(let i=1;i<p.length;i++)edge(p[i-1],p[i],'#087967',5);edge(z,p[0],'#be490e',5);edge(z,p[p.length-1],'#be490e',5)}
for(let i=0;i<n;i++){const [x,y]=pos[i];ctx.beginPath();ctx.arc(x,y,15,0,2*pi);ctx.fillStyle=phase===3?(colors[i]?'#075e53':'#254660'):i===z?'#be490e':p.includes(i)?'#087967':i>=[16,16,19][phase]?'#f2c49e':'#27475e';ctx.fill();ctx.strokeStyle='#f9faf7';ctx.lineWidth=2;ctx.stroke();ctx.fillStyle=ctx.fillStyle==='#f2c49e'?'#273749':'#fff';ctx.textAlign='center';ctx.font='bold 14px system-ui';ctx.fillText(i,x,y+5)}
el('all').textContent=show?'Show all edges':'Highlight chain';
el('explain').textContent=p.length?'Chain '+(k+1)+' of '+paths.length+'  ·  '+p.join(' → ')+'  ·  Vertex '+z+' closes this chain. It serves '+paths.filter(a=>a[1]===z).length+' of the chains that needed a closing vertex in this round.':phase===3?'Each pair of points has exactly one common line. Every pair of lines meets at exactly one point.':phase===0?'With three pairs of tips, there are three longest chains.':'There are '+n+' vertices at this stage. '+(n===26?'All 5,616 longest chains now close.':'The next round will need seven more vertices.');
}
tabs.forEach((b,i)=>b.onclick=()=>{phase=i;k=0;show=true;draw()});function move(d){let n=rows[phase-1].length;k=(k+n+d)%n;show=true;draw()}el('next').onclick=()=>move(1);el('prev').onclick=()=>move(-1);el('all').onclick=()=>{show=!show;draw()};draw()
</script></html>"""
(D/'Y_to_26.html').write_text(html.replace('=DATA,','= '+json.dumps(data)+','))
