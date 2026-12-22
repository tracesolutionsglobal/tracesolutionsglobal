// node render.js page.html starts.json(or -) DURATION out.mp4
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const [page,startsF,dur,out]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:720,height:1280}});
await p.goto('file://'+process.cwd()+'/'+page);await p.evaluate(()=>window.ready);
if(startsF&&startsF!='-')await p.evaluate(a=>window.setStarts(a),JSON.parse(fs.readFileSync(startsF)));
const tmp=out.replace(/\.mp4$/,'')+'.part.mp4';
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',tmp]);
const N=Math.round(parseFloat(dur)*30);for(let i=0;i<N;i++){const d=await p.evaluate(t=>{draw(t);return C.toDataURL('image/jpeg',.92)},i/30);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();ff.on('close',c=>{if(c===0)fs.renameSync(tmp,out);console.log('ffmpeg',c);b.close()})})();
