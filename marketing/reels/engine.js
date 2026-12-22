// TSG Reel engine: dark green UI-motion style. 720x1280, draw(t) renders one frame.
// A video = window.SCENES: [{t0, dur, head:"Line one|Line *two*", draw:(lt,k,S)=>{}}]  (*word* = green)
const C=document.getElementById('c'),X=C.getContext('2d');
const P={bg:'#011A1F',bg2:'#012228',card:'#0B3A40',card2:'#0E4A52',line:'rgba(45,190,108,.28)',g:'#2DBE6C',g2:'#158A49',mint:'#CDEFD9',paper:'#FCFBF6',dim:'rgba(252,251,246,.55)',coral:'#FB7250'};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const oc=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const oq=x=>{x=cl(x);return 1-Math.pow(1-x,5)};
const back=x=>{x=cl(x);const c1=1.15,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const pr=(t,t0,d=.4)=>cl((t-t0)/d);
const lerp=(a,b,k)=>a+(b-a)*k;
function rr(x,y,w,h,r){X.beginPath();X.roundRect(x,y,w,h,r)}
function A(a,fn){if(a<=0)return;X.save();X.globalAlpha*=Math.min(1,a);fn();X.restore()}
function F(w,s){return (w>=700?'700 ':w>=600?'600 ':w>=500?'500 ':'400 ')+s+'px '+(w>=600?'PB':'DM')}
function glow(x,y,r,a,col='45,190,108'){if(!(r>1)||a<=0)return;const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,'rgba('+col+','+a+')');g.addColorStop(1,'rgba('+col+',0)');X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r)}
function bgDraw(t){X.fillStyle=P.bg;X.fillRect(0,0,720,1280);
 glow(360+Math.sin(t*.4)*120,700+Math.cos(t*.3)*80,620,.22);glow(120+Math.cos(t*.25)*60,260,380,.10);
 // subtle grid
 X.strokeStyle='rgba(205,239,217,.035)';X.lineWidth=1;for(let x=0;x<=720;x+=48){X.beginPath();X.moveTo(x,0);X.lineTo(x,1280);X.stroke()}for(let y=(t*8)%48;y<=1280;y+=48){X.beginPath();X.moveTo(0,y);X.lineTo(720,y);X.stroke()}
 // vignette
 const v=X.createRadialGradient(360,640,300,360,640,900);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.55)');X.fillStyle=v;X.fillRect(0,0,720,1280)}
// headline: words rise in with mask; *word* green; | = new line
function headline(txt,lt,y=150,size=60,stagger=.07,out=0){const lines=txt.split('|');let wi=0;X.textBaseline='alphabetic';
 lines.forEach((ln,li)=>{let x=56;const yy=y+li*size*1.12;for(let w of ln.split(' ')){if(w.startsWith('*'))headline.g=true;const green=!!headline.g;if(/\*[.,!?]?$/.test(w))headline.g=false;const clean=w.replace(/\*/g,'');X.font=F(700,size);const ww=X.measureText(clean+' ').width;
  const k=oq(pr(lt,.05+wi*stagger,.5));const ko=io(cl(out));
  X.save();X.beginPath();X.rect(x-4,yy-size*1.05,ww+8,size*1.35);X.clip();X.globalAlpha=k*(1-ko);X.fillStyle=green?P.g:P.paper;X.fillText(clean,x,yy+(1-k)*size*1.1-ko*size*1.1);X.restore();x+=ww;wi++}})}
function card(x,y,w,h,a=1,r=22,fill=P.card,stroke=P.line){A(a,()=>{X.fillStyle=fill;rr(x,y,w,h,r);X.fill();X.strokeStyle=stroke;X.lineWidth=2;X.stroke()})}
function txt(s,x,y,size=26,col=P.paper,w=500,align='left'){X.font=F(w,size);X.fillStyle=col;X.textAlign=align;X.textBaseline='middle';X.fillText(s,x,y);X.textAlign='left'}
function searchBar(x,y,w,q,lt,t0=0,typeDur=1.0,a=1){A(a,()=>{X.fillStyle=P.card;rr(x,y,w,86,43);X.fill();X.strokeStyle=P.g;X.lineWidth=3;X.stroke();
 X.strokeStyle=P.g;X.lineWidth=5;X.lineCap='round';X.beginPath();X.arc(x+50,y+40,13,0,7);X.stroke();X.beginPath();X.moveTo(x+60,y+50);X.lineTo(x+72,y+62);X.stroke();
 const n=Math.floor(q.length*cl((lt-t0)/typeDur));let fs=30;X.font=F(500,fs);while(fs>18&&X.measureText(q).width>w-94-34){fs--;X.font=F(500,fs)}txt(q.slice(0,n),x+94,y+44,fs,P.paper,500);if(Math.floor(lt*3)%2==0||n<q.length){X.font=F(500,fs);const ww=X.measureText(q.slice(0,n)).width;X.fillStyle=P.g;X.fillRect(x+98+ww,y+44-fs*.6,3,fs*1.2)}})}
function resultRow(x,y,w,name,sub,a,hi=0,rank=null){A(a,()=>{X.fillStyle=hi>0?'rgba(45,190,108,'+(.16*hi)+')':P.card;rr(x,y,w,96,20);X.fill();X.strokeStyle=hi>0?P.g:P.line;X.lineWidth=hi>0?3:2;X.stroke();
 X.fillStyle=hi>0?P.g:P.card2;rr(x+18,y+18,60,60,14);X.fill();if(rank){txt(rank,x+48,y+49,26,hi>0?P.bg:P.mint,700,'center')}
 txt(name,x+98,y+36,27,P.paper,600);txt(sub,x+98,y+68,21,P.dim,400)})}
function notif(x,y,w,icon,title,sub,a,dy=0){A(a,()=>{X.save();X.translate(0,dy);X.fillStyle='rgba(14,74,82,.96)';rr(x,y,w,92,24);X.fill();X.strokeStyle=P.line;X.lineWidth=2;X.stroke();
 X.fillStyle=P.g;rr(x+18,y+18,56,56,16);X.fill();txt(icon,x+46,y+48,28,P.bg,700,'center');txt(title,x+92,y+36,25,P.paper,600);txt(sub,x+92,y+66,20,P.dim,400);X.restore()})}
function btn(x,y,s,a=1,sc=1,fill=P.g,fg=P.bg,size=28){if(a<=0)return;X.save();X.globalAlpha*=a;X.font=F(700,size);const w=X.measureText(s).width+size*1.6,h=size*2.1;X.translate(x,y);X.scale(sc,sc);X.fillStyle=fill;X.shadowColor='rgba(45,190,108,.55)';X.shadowBlur=30;rr(-w/2,-h/2,w,h,h/2);X.fill();X.shadowBlur=0;txt(s,0,2,size,fg,700,'center');X.restore()}
function phone(cx,cy,w,h,a,fn){A(a,()=>{X.fillStyle='#000';rr(cx-w/2-12,cy-h/2-12,w+24,h+24,44);X.fill();X.strokeStyle='rgba(205,239,217,.25)';X.lineWidth=2;X.stroke();X.save();rr(cx-w/2,cy-h/2,w,h,34);X.clip();X.fillStyle=P.paper;X.fillRect(cx-w/2,cy-h/2,w,h);fn(cx-w/2,cy-h/2,w,h);X.restore()})}
function tap(x,y,lt,t0){const k=pr(lt,t0,.5);if(k<=0||k>=1)return;A(1-k,()=>{X.strokeStyle=P.g;X.lineWidth=4;X.beginPath();X.arc(x,y,16+k*50,0,7);X.stroke()});A(1-cl((lt-t0-.25)/.3),()=>{X.fillStyle='rgba(252,251,246,.85)';X.beginPath();X.arc(x,y,14,0,7);X.fill()})}
function counter(x,y,v,lt,t0,d,size=120,col=P.paper,suffix=''){const n=Math.round(v*oc(pr(lt,t0,d)));txt(n+suffix,x,y,size,col,700,'center')}
function logo(x,y,w,a){if(!(w>1))return;const im=document.getElementById('wm');if(!im||a<=0)return;A(a,()=>{const h=w*im.naturalHeight/im.naturalWidth;X.drawImage(im,x-w/2,y-h/2,w,h)})}
function spark(x,y,lt,t0,n=10,col=P.g){for(let i=0;i<n;i++){const k=pr(lt,t0,.7);if(k<=0||k>=1)continue;const a=i/n*6.283+t0,r=30+k*110;A(1-k,()=>{X.fillStyle=i%2?col:P.mint;X.beginPath();X.arc(x+Math.cos(a)*r,y+Math.sin(a)*r,5*(1-k)+1.5,0,7);X.fill()})}}
function endCard(lt,cta,url,head){logo(360,470,520,oc(pr(lt,.1,.6)));glow(360,470,360,.25*oc(pr(lt,.1,.8)));
 A(oc(pr(lt,.45,.5)),()=>{X.save();X.translate(0,(1-oc(pr(lt,.45,.5)))*30);txt(head[0],360,650,52,P.paper,700,'center');txt(head[1],360,716,52,P.g,700,'center');X.restore()});
 const b=back(pr(lt,.9,.5));btn(360,860,cta,b>0?1:0,b,P.g,P.bg,30);
 A(oc(pr(lt,1.3,.5)),()=>txt(url,360,960,28,P.mint,600,'center'))}
// scene runner with push transition
const TR=.45;
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;bgDraw(t);const S=window.SCENES;let i=0;for(let k=0;k<S.length;k++)if(t>=S[k].t0)i=k;
 const run=(k,alpha,dy,sc)=>{const s=S[k];const lt=t-s.t0;const outK=s.dur?cl((t-(s.t0+s.dur-TR))/TR):0;X.save();X.globalAlpha=alpha;X.translate(360,640);X.scale(sc,sc);X.translate(-360,-640+dy);
  if(s.head)headline(s.head,lt,s.hy||150,s.hs||60,.07,outK);if(s.draw)s.draw(lt,t);X.restore()};
 const s=S[i];const k=io(cl((t-s.t0)/TR));
 if(k<1&&i>0){run(i-1,cl(1-k*2.2),-k*140,1-.05*k)}
 const ki=oc(cl((k-.25)/.75));const drift=1+.025*cl((t-s.t0)/(s.dur||5));run(i,ki,(1-ki)*150,drift*(0.95+.05*ki));
 if(window.OVER)window.OVER(t)}
window.ready=(async()=>{for(const f of ['700 60px PB','600 30px PB','400 30px DM','500 30px DM'])await document.fonts.load(f);for(const im of document.images){if(!im.complete)await new Promise(r=>im.onload=r)}return true})();
