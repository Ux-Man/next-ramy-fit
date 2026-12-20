from pathlib import Path
import json,re,subprocess
p=Path('dist');out=p/'media/guided';out.mkdir(exist_ok=True);ds=json.loads((p/'guided-rows.json').read_text());existing=json.loads((p/'gemy-assets.json').read_text());old=json.loads((p/'motion-data.js').read_text().removeprefix('const motionData=').rstrip(';\n'));old={m['slug']:m for d in old for m in d};assets={}
def run(a):subprocess.run(a,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for slug in dict.fromkeys(r[0] for d in ds for r in d):
 if slug in existing:assets[slug]=existing[slug];continue
 gif=p/'media/motion'/(slug+'.gif');vid=out/(slug+'.mp4');source='https://musclewiki.com/exercise/'+slug
 if gif.exists():
  run(['ffmpeg','-y','-i',str(gif),'-an','-c:v','libx264','-threads','1','-pix_fmt','yuv420p','-movflags','+faststart',str(vid)])
 else:
  page=Path('/tmp/'+slug+'.html');run(['curl','-fLsS','--max-time','45',source,'-o',str(page)]);videos=re.findall(r'<video[^>]+src="([^"]+)"',page.read_text());assert videos,slug
  run(['curl','-fLsS','--max-time','60','https://musclewiki.com'+videos[-1],'-o',str(vid)])
  gif=out/(slug+'.gif');run(['ffmpeg','-y','-i',str(vid),'-filter_complex','fps=10,scale=400:-1,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse',str(gif)])
  run(['ffmpeg','-y','-i',str(vid),'-frames:v','1',str(gif.with_suffix('.jpg'))])
 assets[slug]={'source':source,'credit':'MuscleWiki','gif':str(gif.relative_to(p)),'video':str(vid.relative_to(p))};print('OK',slug,flush=True)
(p/'guided-motion.js').write_text('const motionData='+json.dumps([[assets[r[0]] for r in d] for d in ds],ensure_ascii=False)+';')
(p/'guided-media.json').write_text(json.dumps({i+1:[assets[r[0]]['gif'] for r in d] for i,d in enumerate(ds)}))
print('DONE',len(assets))
