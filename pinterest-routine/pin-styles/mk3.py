import json
F='file:///home/claude/shahmikh-site/public/fonts/'
H='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:J;font-weight:700;src:url(%splus-jakarta-sans-latin-700-normal.woff2)}
@font-face{font-family:J;font-weight:800;src:url(%splus-jakarta-sans-latin-800-normal.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1000px;height:1500px;font-family:J,sans-serif;position:relative;overflow:hidden}
.foot{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font-weight:800;font-size:34px;z-index:5}
%s</style></head><body>%s</body></html>'''
FOOT='<div class="foot"><span>Syed Shahmikh Ali</span><span>shahmikh.com</span></div>'
P={}

# 1 cheat-sheet table: Java String methods
rows=[('length()','The last valid index is length() - 1'),
('substring(from, to)','Includes from, excludes the character at to'),
('indexOf(text)','Returns -1 when the text is not found'),
('equals(other)','Use it, not ==, to compare Strings'),
('toUpperCase() / trim()','Return a new String, so assign the result')]
tr=''.join('<div class="r"><b>%s</b><span>%s</span></div>'%r for r in rows)
P['java-cheatsheet']=('''body{background:#ECFDF5;color:#064E3B}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em;color:#059669}
h1{position:absolute;top:130px;left:64px;right:64px;font-weight:800;font-size:104px;line-height:1.0;letter-spacing:-.02em}
h1 em{font-style:normal;background:#6EE7B7;padding:0 14px;border-radius:14px}
.t{position:absolute;left:64px;right:64px;top:520px;border-radius:30px;overflow:hidden;box-shadow:0 10px 0 #A7F3D0;background:#fff}
.hd{display:flex;background:#064E3B;color:#fff;font-weight:800;font-size:30px;letter-spacing:.08em;padding:24px 36px}
.hd span:first-child{width:440px}
.r{display:flex;align-items:center;padding:0 36px;height:134px;border-top:3px solid #D1FAE5;font-size:38px}
.r:nth-child(odd){background:#F0FDF9}
.r b{width:440px;flex:none;font-family:ui-monospace,Menlo,monospace;font-weight:800;font-size:30px;color:#047857}
.r span{font-weight:700;line-height:1.2;font-size:33px}
.n{position:absolute;left:64px;right:64px;top:1330px;font-weight:800;font-size:38px;color:#047857}
.foot{color:#064E3B}''',
'<div class="k">JAVA FOR BEGINNERS</div><h1>Java <em>String</em> methods cheat sheet</h1>'
'<div class="t"><div class="hd"><span>METHOD</span><span>REMEMBER</span></div>'+tr+'</div>'
'<div class="n">Strings cannot be changed.</div>'+FOOT)

# 2 waffle chart: AP CSP multiple choice
sq=''
for i in range(70):
    c='a' if i<57 else ('b' if i<62 else 'c')
    sq+='<i class="%s"></i>'%c
P['csp-waffle']=('''body{background:#0F172A;color:#F8FAFC}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em;color:#FBBF24}
h1{position:absolute;top:130px;left:64px;right:64px;font-weight:800;font-size:100px;line-height:1.0;letter-spacing:-.02em}
h1 em{font-style:normal;color:#FBBF24}
.g{position:absolute;left:65px;top:480px;width:870px;display:flex;flex-wrap:wrap;gap:10px}
.g i{width:78px;height:78px;border-radius:16px;display:block}
.a{background:#38BDF8}.b{background:#FBBF24}.c{background:#F472B6}
.lg{position:absolute;left:64px;right:64px;top:1130px;font-weight:700;font-size:36px;line-height:1.25}
.lg div{display:flex;align-items:center;gap:22px;margin-bottom:14px}
.lg i{flex:none;width:40px;height:40px;border-radius:10px}
.lg b{font-weight:800}
.s{position:absolute;right:64px;top:1105px}
.foot{color:#F8FAFC}''',
'<div class="k">AP COMPUTER SCIENCE PRINCIPLES</div><h1>70 questions in <em>120 minutes</em></h1>'
'<div class="g">'+sq+'</div>'
'<div class="lg"><div><i class="a"></i><span><b>57</b> single-select</span></div>'
'<div><i class="b"></i><span><b>5</b> single-select with a reading passage</span></div>'
'<div><i class="c"></i><span><b>8</b> multiple-select: pick 2 answers</span></div></div>'+FOOT)

# 3 flowchart: debugging Java
P['debug-flow']=('''body{background:#FFF7ED;color:#431407}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em;color:#EA580C}
h1{position:absolute;top:130px;left:64px;right:64px;font-weight:800;font-size:100px;line-height:1.0;letter-spacing:-.02em}
h1 em{font-style:normal;color:#EA580C}
.q{position:absolute;left:64px;width:360px;height:190px;background:#431407;color:#fff;border-radius:28px;padding:26px;font-weight:800;font-size:38px;line-height:1.12;display:flex;align-items:center}
.a{position:absolute;left:520px;right:64px;height:230px;background:#fff;border:5px solid #EA580C;border-radius:28px;padding:24px 30px;font-weight:700;font-size:31px;line-height:1.22;display:flex;flex-direction:column;justify-content:center}
.a b{display:block;font-weight:800;font-size:36px;color:#EA580C;margin-bottom:6px}
.ar{position:absolute;left:444px;width:56px;font-weight:800;font-size:30px;color:#EA580C;text-align:center}
.dn{position:absolute;left:215px;font-weight:800;font-size:30px;color:#EA580C;width:100px;text-align:center}
.foot{color:#431407}''',
'<div class="k">JAVA DEBUGGING</div><h1>Which error <em>do you have?</em></h1>'
'<div class="q" style="top:470px">Did javac report an error?</div><div class="ar" style="top:540px">Yes</div>'
'<div class="a" style="top:450px"><b>Compile error</b>The caret marks where it got confused. Fix the first one, then recompile.</div>'
'<div class="dn" style="top:672px">No &#8595;</div>'
'<div class="q" style="top:740px">Did it crash with an exception?</div><div class="ar" style="top:810px">Yes</div>'
'<div class="a" style="top:720px"><b>Runtime error</b>The first line names the exception. Start at the first line that mentions your own file.</div>'
'<div class="dn" style="top:942px">No &#8595;</div>'
'<div class="q" style="top:1010px">Wrong answer, no error?</div><div class="ar" style="top:1080px">Yes</div>'
'<div class="a" style="top:990px"><b>Logic bug</b>Predict the output by hand, print the values, find the first line where they differ.</div>'+FOOT)

# 4 vertical timeline: Security+ dates
ev=[('Before the exam','CompTIA recommends about two years as a security administrator','#6366F1'),
('17 Nov 2026','Security+ SY0-801 launched','#10B981'),
('11 Jun 2027','Security+ SY0-701 retires in English','#F59E0B')]
tl=''
for i,(d,t,c) in enumerate(ev):
    y=540+i*290
    tl+='<div class="e" style="top:%dpx"><i style="background:%s"></i><div><b style="color:%s">%s</b><span>%s</span></div></div>'%(y,c,c,d,t)
P['secplus-timeline']=('''body{background:#0B1220;color:#F1F5F9}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em;color:#818CF8}
h1{position:absolute;top:130px;left:64px;right:64px;font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-.02em}
h1 em{font-style:normal;color:#818CF8}
.line{position:absolute;left:107px;top:580px;width:10px;height:600px;background:#334155;border-radius:5px}
.e{position:absolute;left:64px;right:64px;display:flex;gap:44px;align-items:flex-start}
.e i{flex:none;width:96px;height:96px;border-radius:50%;border:12px solid #0B1220;box-shadow:0 0 0 6px #334155}
.e b{display:block;font-weight:800;font-size:62px;line-height:1}
.e span{display:block;font-weight:700;font-size:40px;line-height:1.2;margin-top:12px;max-width:720px}
.n{position:absolute;left:64px;right:64px;top:1330px;font-weight:800;font-size:36px;color:#94A3B8}
.foot{color:#F1F5F9}''',
'<div class="k">CYBERSECURITY CAREER</div><h1>Security+ dates to <em>check first</em></h1><div class="line"></div>'+tl+
'<div class="n">Confirm on the official CompTIA page.</div>'+FOOT)

# 5 topic grid: IGCSE paper 1
tp=[('1','Data representation','#F97316'),('2','Data transmission','#0EA5E9'),('3','Hardware','#8B5CF6'),
('4','Software','#10B981'),('5','The internet and its uses','#EC4899'),('6','Automated and emerging technologies','#EAB308')]
tt=''.join('<div class="c" style="background:%s"><b>%s</b><span>%s</span></div>'%(c,n,t) for n,t,c in tp)
P['igcse-grid']=('''body{background:#FAF5FF;color:#2E1065}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em;color:#7C3AED}
h1{position:absolute;top:130px;left:64px;right:64px;font-weight:800;font-size:100px;line-height:1.0;letter-spacing:-.02em}
h1 em{font-style:normal;color:#7C3AED}
.ch{position:absolute;left:64px;right:64px;top:420px;display:flex;gap:14px}
.ch div{flex:1;background:#2E1065;color:#fff;border-radius:20px;padding:16px 8px;text-align:center;font-weight:800;font-size:27px;line-height:1.15}
.gr{position:absolute;left:64px;right:64px;top:560px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.c{height:222px;border-radius:32px;padding:28px 32px;color:#fff;position:relative;overflow:hidden}
.c b{position:absolute;right:22px;top:-12px;font-weight:800;font-size:170px;line-height:1;opacity:.28}
.c span{position:absolute;left:32px;bottom:28px;right:90px;font-weight:800;font-size:42px;line-height:1.1}
.n{position:absolute;left:64px;right:64px;top:1330px;font-weight:800;font-size:36px;color:#6D28D9}
.foot{color:#2E1065}''',
'<div class="k">IGCSE COMPUTER SCIENCE 0478</div><h1>Paper 1 covers <em>6 topics</em></h1>'
'<div class="ch"><div>1h 45</div><div>75 marks</div><div>50%</div><div>No calculator</div></div>'
'<div class="gr">'+tt+'</div>'
'<div class="n">Logic gates are on Paper 2, not Paper 1.</div>'+FOOT)

# 6 hazard poster: ArrayList
P['arraylist-warning']=('''body{background:#FFD60A;color:#111}
.hz{position:absolute;left:0;right:0;height:90px;background:repeating-linear-gradient(-45deg,#111 0 40px,#FFD60A 40px 80px)}
.k{position:absolute;top:150px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em}
h1{position:absolute;top:210px;left:64px;right:64px;font-weight:800;font-size:96px;line-height:1.2;letter-spacing:-.03em}
h1 em{font-style:normal;background:#111;color:#FFD60A;padding:0 16px;border-radius:12px}
.ex{position:absolute;left:64px;right:64px;top:700px;background:#111;color:#FFD60A;border-radius:28px;padding:36px 42px;font-family:ui-monospace,Menlo,monospace;font-weight:800;font-size:40px;line-height:1.3}
.ex small{display:block;font-family:J,sans-serif;font-weight:700;font-size:32px;color:#fff;margin-top:10px}
.fx{position:absolute;left:64px;right:64px;top:960px;background:#fff;border:8px solid #111;border-radius:28px;padding:34px 42px;font-weight:700;font-size:38px;line-height:1.25}
.fx b{display:block;font-weight:800;font-size:46px;margin-bottom:8px}
.foot{color:#111;bottom:130px}''',
'<div class="hz" style="top:0"></div><div class="k">AP COMPUTER SCIENCE A · ARRAYLIST</div>'
'<h1>Never remove inside an <em>enhanced for</em></h1>'
'<div class="ex">ConcurrentModificationException<small>Adding or removing inside an enhanced for loop can cause it.</small></div>'
'<div class="fx"><b>The fix for removing</b>Removing while moving forward shifts later items left, so a plain for loop skips one. Loop backwards.</div>'
+FOOT+'<div class="hz" style="bottom:0"></div>')

# 7 two doors: SOC vs cloud security
P['two-doors']=('''body{background:linear-gradient(180deg,#1E1B4B,#312E81 60%,#4C1D95);color:#fff}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em;color:#C4B5FD}
h1{position:absolute;top:130px;left:64px;right:64px;font-weight:800;font-size:100px;line-height:1.0;letter-spacing:-.02em}
h1 em{font-style:normal;color:#FDBA74}
.d{position:absolute;top:470px;width:420px;height:740px;border-radius:210px 210px 28px 28px;padding:200px 34px 0;text-align:center}
.d:before{content:"";position:absolute;left:50%;top:70px;width:96px;height:96px;margin-left:-48px;border-radius:50%;background:rgba(255,255,255,.25)}
.d b{display:block;font-weight:800;font-size:56px;line-height:1.05;margin-bottom:22px}
.d span{display:block;font-weight:700;font-size:35px;line-height:1.25}
.d u{display:block;text-decoration:none;font-weight:800;font-size:30px;margin-top:26px;opacity:.85}
.n{position:absolute;left:64px;right:64px;top:1275px;text-align:center;font-weight:800;font-size:40px;color:#DDD6FE}
.foot{color:#fff}''',
'<div class="k">CYBERSECURITY CAREER</div><h1>SOC or <em>cloud security</em> first?</h1>'
'<div class="d" style="left:64px;background:#EA580C"><b>SOC analyst</b><span>Watches for threats and investigates alerts</span><u>Reacting to evidence</u></div>'
'<div class="d" style="right:64px;background:#0891B2"><b>Cloud security engineer</b><span>Designs and fixes cloud account setup and who can reach what</span><u>Building so problems never happen</u></div>'
'<div class="n">You do not have to choose forever.</div>'+FOOT)

names=list(P)
for n in names:
    css,body=P[n]
    open('/home/claude/pins5/%s.html'%n,'w').write(H%(F,F,css,body))
json.dump(names,open('/home/claude/pins5/list.json','w'))
print(names)
