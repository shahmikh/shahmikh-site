import json,os
F='file:///home/claude/shahmikh-site/public/fonts/'
OUT='/home/claude/pins6/'
H='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:J;font-weight:700;src:url(%splus-jakarta-sans-latin-700-normal.woff2)}
@font-face{font-family:J;font-weight:800;src:url(%splus-jakarta-sans-latin-800-normal.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1000px;height:1500px;font-family:J,sans-serif;position:relative;overflow:hidden}
.foot{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font-weight:800;font-size:34px;z-index:5}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em}
h1{position:absolute;left:64px;right:64px;font-weight:800;line-height:1.0;letter-spacing:-.02em}
.m{font-family:ui-monospace,Menlo,monospace;font-weight:800}
%s</style></head><body>%s</body></html>'''
FOOT='<div class="foot"><span>Syed Shahmikh Ali</span><span>shahmikh.com</span></div>'
P={}

# 1 quiz card with answer reveal: python if/elif
P['py-quiz']=('''body{background:#FEF3C7;color:#78350F}
.k{color:#B45309}
h1{top:130px;font-size:110px}
h1 em{font-style:normal;background:#FCD34D;padding:0 14px;border-radius:14px}
.code{position:absolute;left:64px;right:64px;top:420px;background:#1C1917;color:#FDE68A;border-radius:28px;padding:36px 48px;font-size:40px;line-height:1.4}
.code i{font-style:normal;color:#FCA5A5}
.q{position:absolute;left:64px;right:64px;top:930px;font-weight:800;font-size:46px}
.a{position:absolute;left:64px;right:64px;top:1010px;background:#fff;border:6px dashed #D97706;border-radius:28px;padding:34px 44px}
.a small{display:block;font-weight:800;font-size:28px;letter-spacing:.12em;color:#B45309;margin-bottom:10px}
.a b{display:block;font-size:56px;font-weight:800;margin-bottom:12px}
.a span{font-weight:700;font-size:34px;line-height:1.3}
.foot{color:#78350F}''',
'<div class="k">PYTHON FOR BEGINNERS</div><h1>What does this <em>print?</em></h1>'
'<div class="code m">score = 85<br><i>if</i> score &gt;= 50:<br>&nbsp;&nbsp;&nbsp;&nbsp;print("pass")<br><i>elif</i> score &gt;= 80:<br>&nbsp;&nbsp;&nbsp;&nbsp;print("distinction")<br><i>else</i>:<br>&nbsp;&nbsp;&nbsp;&nbsp;print("not yet")</div>'
'<div class="q">Predict first. Then check.</div>'
'<div class="a"><small>ANSWER</small><b class="m">pass</b><span>85 is at least 50, and that test comes first. Put the strictest condition at the top.</span></div>'+FOOT)

# 2 boarding pass: Network+ -> Security+ / CCNA
P['cert-ticket']=('''body{background:#0C4A6E;color:#fff}
.k{color:#7DD3FC}
h1{top:130px;font-size:104px}
h1 em{font-style:normal;color:#FDE047}
.t{position:absolute;left:64px;right:64px;top:520px;background:#F0F9FF;color:#0C4A6E;border-radius:36px;height:620px}
.t:before,.t:after{content:"";position:absolute;top:360px;width:70px;height:70px;border-radius:50%;background:#0C4A6E}
.t:before{left:-35px}.t:after{right:-35px}
.top{padding:44px 54px;height:395px;border-bottom:5px dashed #7DD3FC}
.top small,.bt small{display:block;font-weight:800;font-size:26px;letter-spacing:.14em;color:#0369A1}
.top b{display:block;font-size:84px;font-weight:800;margin:6px 0 14px;letter-spacing:-.02em}
.top span{font-weight:700;font-size:36px;line-height:1.25}
.bt{display:flex;gap:30px;padding:30px 54px}
.bt div{flex:1}
.bt b{display:block;font-size:50px;font-weight:800;margin:4px 0 8px}
.bt span{font-weight:700;font-size:30px;line-height:1.2}
.n{position:absolute;left:64px;right:64px;top:1200px;font-weight:700;font-size:34px;line-height:1.3;color:#BAE6FD}
.foot{color:#fff}''',
'<div class="k">IT CERTIFICATIONS</div><h1>Your <em>first</em> certification</h1>'
'<div class="t"><div class="top"><small>DEPART WITH</small><b>Network+</b><span>New to IT? Start here. Networking sits underneath both of the other exams.</span></div>'
'<div class="bt"><div><small>THEN, FOR SECURITY</small><b>Security+</b><span>Security analyst work</span></div><div><small>OR, FOR NETWORKS</small><b>CCNA</b><span>Routers and switches</span></div></div></div>'
'<div class="n">My recommendation, not an official rule. Check each provider for current exam dates.</div>'+FOOT)

# 3 calendar: CCNA Feb 2027
cells=''
for _ in range(0):pass
days=''
for d in range(1,29):
    c=''
    if d==2:c=' class="r"'
    if d==3:c=' class="g"'
    days+='<i%s>%d</i>'%(c,d)
P['ccna-calendar']=('''body{background:#F8FAFC;color:#0F172A}
.k{color:#0369A1}
h1{top:130px;font-size:104px}
h1 em{font-style:normal;background:#FDE68A;padding:0 12px;border-radius:14px}
.cal{position:absolute;left:64px;right:64px;top:500px;background:#fff;border-radius:30px;box-shadow:0 10px 0 #CBD5E1;overflow:hidden}
.mh{background:#0369A1;color:#fff;font-weight:800;font-size:44px;padding:26px 40px;letter-spacing:.04em}
.dw{display:grid;grid-template-columns:repeat(7,1fr);padding:18px 20px 0;font-weight:800;font-size:24px;color:#64748B;text-align:center}
.dg{display:grid;grid-template-columns:repeat(7,1fr);gap:8px;padding:10px 20px 26px}
.dg i{font-style:normal;font-weight:700;font-size:36px;text-align:center;line-height:96px;height:96px;border-radius:18px;background:#F1F5F9}
.dg i.r{background:#DC2626;color:#fff;font-weight:800}
.dg i.g{background:#16A34A;color:#fff;font-weight:800}
.lg{position:absolute;left:64px;right:64px;top:1130px;font-weight:700;font-size:36px;line-height:1.3}
.lg div{display:flex;gap:22px;align-items:flex-start;margin-bottom:20px}
.lg i{flex:none;width:40px;height:40px;border-radius:10px;margin-top:4px}
.lg b{font-weight:800}
.foot{color:#0F172A}''',
'<div class="k">CISCO CCNA 200-301</div><h1>CCNA has a <em>deadline</em></h1>'
'<div class="cal"><div class="mh">FEBRUARY 2027</div><div class="dw"><span>MON</span><span>TUE</span><span>WED</span><span>THU</span><span>FRI</span><span>SAT</span><span>SUN</span></div><div class="dg">'+days+'</div></div>'
'<div class="lg"><div><i style="background:#DC2626"></i><span><b>2 Feb:</b> last day to test for v1.1</span></div><div><i style="background:#16A34A"></i><span><b>3 Feb:</b> v2.0 launches for testing</span></div></div>'+FOOT)

# 4 call stack: mystery(5)
P['recursion-stack']=('''body{background:#1E1B4B;color:#fff}
.k{color:#A5B4FC}
h1{top:130px;font-size:104px}
h1 em{font-style:normal;color:#FDE047}
.c{position:absolute;left:64px;right:64px;top:430px;font-size:38px;background:#312E81;border-radius:22px;padding:24px 34px;line-height:1.35}
.s{position:absolute;left:64px;width:640px;height:132px;border-radius:24px;padding:0 30px;display:flex;align-items:center;font-size:31px;white-space:nowrap}
.v{position:absolute;right:50px;width:170px;text-align:center;font-weight:800;font-size:42px;color:#FDE047}
.v small{display:block;font-size:24px;letter-spacing:.1em;color:#A5B4FC}
.dn{position:absolute;left:64px;top:1005px;font-weight:700;font-size:32px;color:#A5B4FC}
.n{position:absolute;left:64px;right:64px;top:1290px;font-weight:800;font-size:38px;line-height:1.25;color:#C7D2FE}
.foot{color:#fff}''',
'<div class="k">AP COMPUTER SCIENCE A</div><h1>Trace recursion <em>on paper</em></h1>'
'<div class="c m">if (n &lt;= 1) return 1;<br>return n + mystery(n - 2);</div>'
'<div class="s m" style="top:640px;background:#4F46E5">mystery(5) = 5 + mystery(3)</div><div class="v" style="top:670px"><small>RETURNS</small>9</div>'
'<div class="s m" style="top:790px;left:104px;background:#6366F1">mystery(3) = 3 + mystery(1)</div><div class="v" style="top:820px"><small>RETURNS</small>4</div>'
'<div class="s m" style="top:940px;left:144px;background:#F59E0B;color:#1C1917">mystery(1) base case</div><div class="v" style="top:970px"><small>RETURNS</small>1</div>'
'<div class="n" style="top:1120px">Go down to the base case, then work back up: 1, then 3 + 1 = 4, then 5 + 4 = 9.</div>'
'<div class="n" style="top:1290px;font-size:34px;color:#A5B4FC">Recursion is tested only in AP CSA multiple choice.</div>'+FOOT)

# 5 Venn: recursion vs 2D arrays
P['csa-venn']=('''body{background:#FFF7ED;color:#431407}
.k{color:#C2410C}
h1{top:130px;font-size:100px}
h1 em{font-style:normal;background:#FDBA74;padding:0 12px;border-radius:14px}
.c{position:absolute;width:560px;height:560px;border-radius:50%;top:470px}
.c1{left:40px;background:rgba(251,146,60,.55)}
.c2{right:40px;background:rgba(56,189,248,.55)}
.l{position:absolute;top:620px;width:300px;text-align:center}
.l b{display:block;font-weight:800;font-size:44px;line-height:1.05;margin-bottom:14px}
.l span{font-weight:700;font-size:30px;line-height:1.2;display:block}
.mid{position:absolute;left:410px;width:180px;top:740px;text-align:center;font-weight:800;font-size:29px;line-height:1.15}
.n{position:absolute;left:64px;right:64px;top:1130px;font-weight:700;font-size:38px;line-height:1.3}
.n b{font-weight:800}
.foot{color:#431407}''',
'<div class="k">AP COMPUTER SCIENCE A</div><h1>Two topics, <em>two skills</em></h1>'
'<div class="c c1"></div><div class="c c2"></div>'
'<div class="l" style="left:60px"><b>Recursion</b><span>Multiple choice only</span><span><br>Trace it</span></div>'
'<div class="l" style="right:60px"><b>2D arrays</b><span>Free-response Question 4</span><span><br>Write it</span></div>'
'<div class="mid">Both in Unit 4: Data Collections</div>'
'<div class="n"><b>Unit 4 is 30% to 40%</b> of the multiple-choice section, so this material is worth the time.</div>'+FOOT)

# 6 diff: or "yes"
P['py-diff']=('''body{background:#0D1117;color:#E6EDF3}
.k{color:#8B949E}
h1{top:130px;font-size:104px}
h1 em{font-style:normal;color:#F85149}
.d{position:absolute;left:64px;right:64px;top:470px;border-radius:24px;overflow:hidden;border:3px solid #30363D;font-size:36px}
.d .h{background:#161B22;padding:22px 34px;font-family:J,sans-serif;font-weight:700;font-size:28px;color:#8B949E}
.d .a,.d .b{padding:34px 34px;line-height:1.35}
.a{background:rgba(248,81,73,.18);color:#FFA198}
.b{background:rgba(63,185,80,.18);color:#7EE787}
.x{position:absolute;left:64px;right:64px;top:1020px;font-weight:700;font-size:38px;line-height:1.35}
.x b{font-weight:800;color:#fff}
.foot{color:#E6EDF3}''',
'<div class="k">PYTHON BUG</div><h1>This <em>if</em> is always true</h1>'
'<div class="d m"><div class="h">answer = "no"</div><div class="a">- if answer == "y" or "yes":</div><div class="b">+ if answer == "y" or answer == "yes":</div></div>'
'<div class="x">Python reads the first line as two tests. The second is just the text "yes", which counts as true because it is not empty.<br><br><b>Write both comparisons out.</b></div>'+FOOT)

# 7 sticky notes: kids 8-week plan
notes=[('Week 1','What is AI, and how does a computer see?','#FDE68A','-2'),
('Week 2','Train a simple classifier with your own examples','#FBCFE8','2'),
('Week 3','Audit a small dataset for gaps and fix the data','#BBF7D0','1'),
('Week 4','Decision trees: build a quiz or helper bot','#BAE6FD','-2'),
('Week 5','How chatbots work, with safety rules','#DDD6FE','2'),
('Week 6','Spot made-up answers in a fact-check report','#FED7AA','-1'),
('Week 7','Build week: your own game, helper or AI demo','#FDE68A','1'),
('Week 8','Showcase with a certificate of completion','#FBCFE8','-2')]
nh=''.join('<div class="s" style="background:%s;transform:rotate(%sdeg)"><b>%s</b><span>%s</span></div>'%(c,r,w,t) for w,t,c,r in notes)
P['kids-sticky']=('''body{background:#C4A27A;background-image:radial-gradient(#B8946A 2px,transparent 2px);background-size:30px 30px;color:#1F2937}
.k{color:#4B3621}
h1{top:130px;font-size:100px;color:#1F2937}
h1 em{font-style:normal;background:#fff;padding:0 14px;border-radius:14px}
.g{position:absolute;left:54px;right:54px;top:430px;display:grid;grid-template-columns:1fr 1fr;gap:34px 30px}
.s{height:215px;padding:26px 28px;box-shadow:0 12px 0 rgba(0,0,0,.14);border-radius:6px}
.s b{display:block;font-weight:800;font-size:34px;color:#92400E;margin-bottom:8px}
.s span{font-weight:800;font-size:31px;line-height:1.2}
.n{position:absolute;left:64px;right:64px;top:1370px;font-weight:800;font-size:32px;color:#3B2A18}
.foot{color:#3B2A18;bottom:30px}''',
'<div class="k">FOR CHILDREN AGED 10 TO 14</div><h1>8 weeks of <em>real AI</em></h1><div class="g">'+nh+'</div>'+FOOT)

names=list(P)
for n in names:
    css,body=P[n]
    open(OUT+n+'.html','w').write(H%(F,F,css,body))
json.dump(names,open(OUT+'list.json','w'))
print(names)
