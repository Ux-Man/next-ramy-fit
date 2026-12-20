import pathlib,json,re,subprocess,concurrent.futures
p=pathlib.Path(__file__).resolve().parents[1]/'dist';out=p/'media/gemy';out.mkdir(exist_ok=True);days=json.loads((p/'gemy-rows.json').read_text()); rows={r[0]:r for d in days for r in d}
def run(cmd):subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def get(url,path):run(['curl','-fLsS','--retry','1','--max-time','65',url,'-o',str(path)])
def work(slug):
 try:
  source='https://musclewiki.com/exercise/'+slug;credit='MuscleWiki';vid=out/(slug+'.mp4')
  if slug=='hanging-leg-raise':source='https://www.strengthlog.com/hanging-leg-raise/';credit='StrengthLog'
  if not vid.exists() or vid.stat().st_size<1000:
   tmp=pathlib.Path('/tmp/'+slug+('.gif' if slug=='hanging-leg-raise' else '.mp4'))
   if slug=='hanging-leg-raise':get('https://www.strengthlog.com/wp-content/uploads/2020/03/hanging-leg-raise.gif',tmp)
   else:
    page=pathlib.Path('/tmp/'+slug+'.html');get(source,page);videos=re.findall(r'<video[^>]+src="([^"]+)"',page.read_text());assert videos,slug;url=videos[-1];get('https://musclewiki.com'+url if url.startswith('/') else url,tmp)
   run(['ffmpeg','-y','-i',str(tmp),'-vf','scale=640:-2','-an','-c:v','libx264','-threads','1','-crf','26','-pix_fmt','yuv420p','-movflags','+faststart',str(vid)])
  old=p/'media/motion'/(slug+'.gif');gif=old if old.exists() else out/(slug+'.gif')
  if not gif.exists() or gif.stat().st_size<1000:run(['ffmpeg','-y','-i',str(vid),'-filter_complex','fps=10,scale=400:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse','-threads','1',str(gif)])
  poster=gif.with_suffix('.jpg')
  if not poster.exists():run(['ffmpeg','-y','-i',str(vid),'-frames:v','1','-vf','scale=400:-2',str(poster)])
  print('OK',slug,flush=True);return slug,{'source':source,'credit':credit,'video':'media/gemy/'+slug+'.mp4','gif':str(gif.relative_to(p))}
 except Exception as e:print('FAIL',slug,str(e),flush=True);return slug,None
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:results=dict(pool.map(work,rows))
(p/'gemy-assets.json').write_text(json.dumps(results,ensure_ascii=False))
if all(results.values()):
 (p/'gemy-motion.js').write_text('const motionData='+json.dumps([[results[r[0]] for r in d] for d in days],ensure_ascii=False)+';')
 (p/'gemy-media.json').write_text(json.dumps({i+1:[results[r[0]]['gif'] for r in d] for i,d in enumerate(days)}))
print('DONE',sum(v is not None for v in results.values()),flush=True)
