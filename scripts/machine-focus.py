from pathlib import Path
import json,re
p=Path('dist');days=json.loads((p/'gemy-rows.json').read_text())
changes={
(0,0):('machine-chest-press','ضغط صدر بالجهاز','Machine Chest Press'),
(0,1):('machine-plate-loaded-incline-chest-press','ضغط صدر مائل بالجهاز','Incline Machine Press'),
(0,3):('cable-bar-front-raise','رفع أمامي بالكابل','Cable Front Raise'),
(0,4):('machine-standing-lateral-raise','رفرفة جانبية بالجهاز','Machine Lateral Raise'),
(1,1):('machine-overhand-row','تجديف بالجهاز بقبضة علوية','Machine Overhand Row'),
(1,4):('smith-machine-romanian-deadlift','ديدليفت روماني على سميث','Smith Machine Romanian Deadlift'),
(1,6):('machine-bicep-curl','بايسبس بالجهاز','Machine Biceps Curl'),
(2,0):('machine-hack-squat','هاك سكوات بالجهاز','Machine Hack Squat'),
(2,5):('cable-rope-overhead-tricep-extension','ترايسبس بالحبل فوق الرأس','Cable Rope Overhead Triceps Extension'),
(2,6):('machine-crunch','كرنش البطن بالجهاز','Machine Crunch'),
(3,0):('machine-chest-supported-t-bar-row','تجديف تي بار بالجهاز مع إسناد الصدر','Machine Chest Supported T-Bar Row'),
(3,2):('machine-plate-loaded-low-row','تجديف منخفض بالجهاز','Machine Low Row'),
(3,3):('machine-hip-thrust','دفع الحوض بالجهاز','Machine Hip Thrust'),
(3,5):('machine-reverse-fly','رفرفة كتف خلفي بالجهاز','Rear Delt Machine Fly'),
(3,6):('machine-bicep-curl','بايسبس بالجهاز','Machine Biceps Curl'),
(4,1):('smith-machine-reverse-lunge','اندفاع خلفي على سميث','Smith Machine Reverse Lunge'),
(4,2):('machine-chest-press','ضغط صدر بالجهاز','Machine Chest Press'),
(5,1):('machine-plate-loaded-seal-row','تجديف بالجهاز مع إسناد الصدر','Machine Chest Supported Row'),
(5,6):('machine-bicep-curl','بايسبس بالجهاز','Machine Biceps Curl')}
original=json.loads(json.dumps(days))
for (d,i),v in changes.items():days[d][i][:3]=v
# Crunch replaces hip-flexion movement rather than claiming exact equivalence.
days[2][6][3]='عضلات البطن'
(p/'guided-rows.json').write_text(json.dumps(days,ensure_ascii=False))
(p/'guided-changes.json').write_text(json.dumps({f'{d}-{i}':original[d][i][2] for d,i in changes},ensure_ascii=False))
(p/'image-plan-ar.html').write_text((p/'index.html').read_text())
for old,new in [('app-gemy.js','app-guided.js'),('ar-gemy.js','ar-guided.js'),('ar-session-gemy.js','ar-session-guided.js'),('gemy-notes.js','guided-notes.js')]:
 s=(p/old).read_text().replace('gemy-v1','guided-machines-v1')
 if old=='app-gemy.js':s=re.sub(r'^const plans=.*?;\n','const plans='+json.dumps([[['أمامي A','خلفي A','أمامي B','خلفي B','أمامي C','خلفي C'][d],[[r[2],3,'10–12'] for r in day]] for d,day in enumerate(days)],ensure_ascii=False)+';\n',s,count=1)
 if old=='ar-gemy.js':
  s=re.sub(r'^const names=.*?;\n','const names='+json.dumps([[r[1] for r in d] for d in days],ensure_ascii=False)+';\n',s,count=1).replace('gemy-media.json','guided-media.json').replace('نفس ترتيب وأسماء تمارين الصورة، مع شرح الحركة بالصور المتحركة والفيديو.','تقسيم الصورة مع بدائل أجهزة وكابل وسميث للأوزان الحرة، مع شرح الحركة بالصور المتحركة والفيديو.').replace('البرنامج من الصورة المرفقة','برنامج الأجهزة والكابل')
 if old=='ar-session-gemy.js':s=re.sub(r'const muscleTargets=.*?;\n','const muscleTargets='+json.dumps([[r[3] for r in d] for d in days],ensure_ascii=False)+';\n',s,count=1)
 if old=='gemy-notes.js':
  s=s.replace('من الصورة المرفقة · أمامي / خلفي','أمامي / خلفي · أجهزة وكابل').replace('نفس ترتيب ومجموعات وعدّات الصورة','تقسيم الصورة مع بدائل أجهزة وكابل وسميث').replace('<h2>النسخ والسجلات السابقة</h2>','<h2>النسخ والسجلات السابقة</h2><p><a class="link" href="image-plan-ar.html">برنامج الصورة قبل بدائل الأجهزة ↗</a></p>')
  s=s.replace('<strong>تنبيه السكر والتمرين</strong>','<strong>تنبيه المفاصل والسكر</strong><p>الجهاز ليس ضمانًا لعدم الألم. توقف عن الحركة التي تؤلم المفصل، وراجع طبيبًا أو أخصائي علاج طبيعي لتحديد الحركة والمدى المناسبين لك.</p>')
 (p/new).write_text(s)
s=(p/'index.html').read_text()
for a,b in [('app-gemy.js','app-guided.js'),('ar-gemy.js','ar-guided.js'),('ar-session-gemy.js','ar-session-guided.js'),('gemy-motion.js','guided-motion.js'),('gemy-notes.js','guided-notes.js')]:s=s.replace(a,b)
s=s.replace('</body>','<script src="guided-focus.js"></script></body>').replace('</head>','<link rel="stylesheet" href="guided-focus.css"></head>');(p/'index.html').write_text(s)
