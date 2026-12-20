from pathlib import Path
import zipfile
p=Path('dist');out=p/'media/fonts';out.mkdir(exist_ok=True)
css=''
with zipfile.ZipFile('/workspace/scratch/876bd739c5bf/upload/Thmanyah-Font-Family(3).zip') as z:
 for n in z.namelist():
  if n.endswith('.woff2') and not n.startswith('__MACOSX'):
   name=Path(n).name;(out/name).write_bytes(z.read(n));family=name.split('-')[0];weight={'Light':300,'Regular':400,'Medium':500,'Bold':700,'Black':900}[name.split('-')[1].split('.')[0]];css+=f"@font-face{{font-family:{family};src:url('media/fonts/{name}') format('woff2');font-weight:{weight};font-display:swap}}\n"
(p/'fonts.css').write_text(css)
s=(p/'ar-guided.js').read_text();s=s.replace('<span class="exercise-english" dir="ltr" lang="en">${e[0]}</span>','').replace('<small>${e[1]} مجموعات × ${e[2]} عدّة</small>','<span class="dose"><span><b>${e[1]}</b> مجموعات</span><span><b dir="ltr">${e[2]}</b> عدّة / مجموعة</span></span>');s=s.replace('<div class="row"><div><h2>تمارينك بالحركة</h2><p class="note">GIF متحرك لكل تمرين · اضغط لتكبير الحركة</p></div><button class="secondary" onclick="startRest()">◷ راحة</button></div>','');s=s.replace("'▶ GIF · عرض الحركة'","'▶'");(p/'ar-guided.js').write_text(s)
s=(p/'guided-notes.js').read_text();s=s.replace('<small dir="ltr">${plans[day][1][i][0]}</small>','');s='\n'.join(line for line in s.splitlines() if "main.querySelector('.exercisegrid').insertAdjacentHTML('beforebegin'" not in line and "main.querySelectorAll('.exercise').forEach" not in line);s=s.replace('تعذر تحميل الحركة، افتح المصدر أسفل التمرين','تعذر تحميل الحركة، حاول تحديث الصفحة').replace('الحركات من MuscleWiki وStrengthLog، مع روابط المصدر لكل تمرين.','فيديوهات وصور التمارين: MuscleWiki.').replace('</p></div>\');','</p><a class="link" href="https://musclewiki.com" target="_blank" rel="noopener">MuscleWiki ↗</a></div>\');');(p/'guided-notes.js').write_text(s)
s=(p/'guided-focus.js').read_text().replace('<p lang="en" dir="ltr">${e[0]}</p>','').replace('<span class="tag">٣ مجموعات × ١٠–١٢ عدّة</span>','<span class="dose"><span><b>3</b> مجموعات</span><span><b>10–12</b> عدّة / مجموعة</span></span>');(p/'guided-focus.js').write_text(s)
pth=p/'index.html';s=pth.read_text().replace('</head>','<link rel="stylesheet" href="fonts.css"><link rel="stylesheet" href="polish.css"><script>try{document.documentElement.dataset.theme=localStorage.getItem("next-theme")||"dark"}catch{}</script></head>').replace('</body>','<script src="polish.js"></script></body>');pth.write_text(s)
(p/'en-original.html').write_text((p/'en.html').read_text());s=s.replace('lang="ar" dir="rtl"','lang="en" dir="ltr"').replace('NEXT — برنامج ٦ أيام الرياضي','NEXT — Training').replace('</body>','<script src="en-ui.js"></script></body>');(p/'en.html').write_text(s)
