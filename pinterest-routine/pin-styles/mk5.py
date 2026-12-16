import json,os
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
F='file://'+R+'/public/fonts/'
OUT=os.environ.get('OUT','/home/claude/pins7/')
H='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:J;font-weight:700;src:url(%splus-jakarta-sans-latin-700-normal.woff2)}
@font-face{font-family:J;font-weight:800;src:url(%splus-jakarta-sans-latin-800-normal.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1000px;height:1500px;font-family:J,sans-serif;position:relative;overflow:hidden;font-weight:700}
.foot{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font-weight:800;font-size:34px;z-index:5}
.k{position:absolute;top:76px;left:64px;font-weight:800;font-size:32px;letter-spacing:.1em}
h1{position:absolute;left:64px;right:64px;font-weight:800;line-height:1.02;letter-spacing:-.02em}
.a{position:absolute;left:64px;right:64px}
.m{font-family:ui-monospace,Menlo,monospace;font-weight:800}
%s</style></head><body>%s</body></html>'''
FOOT='<div class="foot"><span>Syed Shahmikh Ali</span><span>shahmikh.com</span></div>'
P={}

# 1 marked exam paper: Python habits struck through, Cambridge pseudocode in red pen
rows=[('total = 0','Total &larr; 0'),('x != y','x &lt;&gt; y'),('print(x)','OUTPUT x'),('17 // 5','DIV(17, 5)'),('17 % 5','MOD(17, 5)'),('range(1, 5)','FOR i &larr; 1 TO 4')]
P['pseudo-marked']=('''body{background:#334155;color:#0F172A}
.paper{position:absolute;left:40px;right:40px;top:40px;bottom:118px;background:#FFFDF7;border-radius:14px}
.k{color:#475569;top:92px;left:92px}
h1{top:146px;left:92px;font-size:88px}
.h{position:absolute;left:92px;right:92px;top:390px;display:flex;font-size:28px;color:#64748B;border-bottom:5px solid #0F172A;padding-bottom:14px;letter-spacing:.08em}
.h span{width:50%}
.r{position:absolute;left:92px;right:92px;height:118px;display:flex;align-items:center;border-bottom:3px solid #CBD5E1;font-size:40px}
.r span{width:50%}
.r s{text-decoration-color:#DC2626;text-decoration-thickness:6px}
.r b{color:#DC2626;transform:rotate(-2deg);display:inline-block}
.n{position:absolute;left:92px;right:92px;top:1190px;font-size:32px;line-height:1.3}
.foot{color:#fff}''',
'<div class="paper"></div><div class="k">IGCSE COMPUTER SCIENCE 0478</div><h1>Python is not<br>pseudocode</h1>'
'<div class="h"><span>YOU WROTE</span><span>WRITE THIS</span></div>'+
''.join('<div class="r m" style="top:%dpx"><span><s>%s</s></span><span><b>%s</b></span></div>'%(445+i*118,a,b) for i,(a,b) in enumerate(rows))+
'<div class="n">Cambridge expects the pseudocode printed in the syllabus. (The 15-mark scenario question also allows Python.)</div>'+FOOT)

# 2 till receipt: IB CS IA marks out of 30
items=[('A','Problem specification',4,'about 300 words'),('B','Planning',4,'about 150 words'),('C','System overview',6,'about 150 words'),('D','Development',12,'about 1,000 words'),('E','Evaluation',4,'about 400 words')]
P['ia-receipt']=('''body{background:#0F766E;color:#1C1917}
.k{color:#CCFBF1}
h1{top:130px;font-size:92px;color:#fff}
.rc{position:absolute;left:130px;right:130px;top:390px;height:940px;background:#FFFEF8;padding:40px 48px;box-shadow:0 18px 0 rgba(0,0,0,.2)}
.z{position:absolute;left:130px;right:130px;top:1330px;height:26px;background:linear-gradient(135deg,#FFFEF8 50%,transparent 50%) 0 0/36px 26px,linear-gradient(225deg,#FFFEF8 50%,transparent 50%) 0 0/36px 26px}
.t{text-align:center;font-size:30px;letter-spacing:.14em;border-bottom:4px dashed #A8A29E;padding-bottom:24px}
.i{display:flex;justify-content:space-between;align-items:baseline;padding:14px 0 0}
.i b{font-size:38px;font-weight:800}
.i em{font-style:normal;font-size:52px;font-weight:800}
.i small{display:block;font-size:26px;color:#78716C;margin-top:4px}
.tot{display:flex;justify-content:space-between;border-top:4px dashed #A8A29E;margin-top:22px;padding-top:18px;font-size:60px;font-weight:800}
.ft{text-align:center;font-size:27px;color:#57534E;margin-top:18px;line-height:1.35}
.foot{color:#fff}''',
'<div class="k">IB COMPUTER SCIENCE IA 2027</div><h1>Where the 30<br>marks go</h1><div class="rc"><div class="t">FIRST ASSESSMENT 2027</div>'+
''.join('<div class="i"><div><b>%s. %s</b><small>%s</small></div><em>%d</em></div>'%(l,n,w,v) for l,n,v,w in items)+
'<div class="tot"><span>TOTAL</span><span>30</span></div><div class="ft">30% of the grade at SL, 20% at HL.<br>35 recommended hours.</div></div><div class="z"></div>'+FOOT)

# 3 cycle: past paper loop
nodes=[(500,590,'1. Attempt','timed, no notes','#0369A1'),(765,850,'2. Mark','official mark scheme','#7C3AED'),(500,1110,'3. Log','why each mark was lost','#C2410C'),(235,850,'4. Redo','2 to 3 days later','#15803D')]
P['paper-loop']=('''body{background:#F1F5F9;color:#0F172A}
.k{color:#0369A1}
h1{top:130px;font-size:96px}
.ring{position:absolute;left:235px;top:590px;width:530px;height:520px;border-radius:50%;border:16px dashed #94A3B8}
.nd{position:absolute;width:340px;height:220px;margin:-110px 0 0 -170px;border-radius:36px;color:#fff;text-align:center;display:flex;flex-direction:column;justify-content:center;padding:0 20px}
.nd b{font-size:52px;font-weight:800;margin-bottom:8px}
.nd span{font-size:29px;line-height:1.2}
.c{position:absolute;left:400px;width:200px;top:828px;text-align:center;font-size:38px;font-weight:800;line-height:1.15;color:#475569}
.n{position:absolute;left:64px;right:64px;top:1275px;font-size:38px;line-height:1.3;text-align:center}
.foot{color:#0F172A}''',
'<div class="k">PAST PAPER REVISION</div><h1>A past paper is<br>a loop, not a test</h1><div class="ring"></div>'+
''.join('<div class="nd" style="left:%dpx;top:%dpx;background:%s"><b>%s</b><span>%s</span></div>'%(x,y,c,t,s) for x,y,t,s,c in nodes)+
'<div class="c">repeat</div><div class="n">Three papers with this loop teach more than ten left unmarked.</div>'+FOOT)

# 4 folder tabs: free guide
tabs=[('Understand it','Explain any topic at your level','#FDE68A'),('Test yourself','Turn notes into quizzes and flashcards','#A7F3D0'),('Plan it','A timetable from your exam date','#BAE6FD'),('Fix mistakes','Get hints, not answers','#FBCFE8'),('Code and CS help','Understand code, find bugs yourself','#DDD6FE'),('For parents','5 questions so AI is for learning, not copying','#FED7AA')]
fh=''
for i,(t,d,c) in enumerate(tabs):
    y=440+i*150
    fh+='<div class="tab" style="top:%dpx;left:%dpx;background:%s">%s</div><div class="fd" style="top:%dpx;background:%s;z-index:%d"><span>%s</span></div>'%(y,64+(i%3)*292,c,t,y+58,c,i+1,d)
P['guide-folders']=('''body{background:#1F2937;color:#111827}
.k{color:#FCD34D}
h1{top:130px;font-size:96px;color:#fff}
.tab{position:absolute;width:288px;height:64px;border-radius:20px 20px 0 0;font-weight:800;font-size:28px;text-align:center;line-height:60px}
.fd{position:absolute;left:64px;right:64px;height:86px;border-radius:14px;padding:0 34px;display:flex;align-items:center;font-size:35px;box-shadow:0 -6px 16px rgba(0,0,0,.25)}
.n{position:absolute;left:64px;right:64px;top:1356px;color:#D1D5DB;font-size:31px}
.foot{color:#fff;bottom:36px}''',
'<div class="k">FREE GUIDE</div><h1>25 AI prompts<br>for studying</h1>'+fh+'<div class="n">Copy, paste and learn, for students and parents.</div>'+FOOT)

# 5 rating meters: study techniques
def meter(y,name,n,c,label):
    seg=''.join('<i style="background:%s"></i>'%(c if j<n else '#E5E7EB') for j in range(5))
    return '<div class="mt" style="top:%dpx"><div class="nm"><b>%s</b><span style="color:%s">%s</span></div><div class="sg">%s</div></div>'%(y,name,c,label,seg)
P['study-meters']=('''body{background:#fff;color:#111827}
.top{position:absolute;left:0;right:0;top:0;height:430px;background:#4C1D95}
.k{color:#DDD6FE}
h1{top:130px;font-size:90px;color:#fff}
.mt{position:absolute;left:64px;right:64px}
.nm{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:16px}
.nm b{font-size:44px;font-weight:800}
.nm span{font-size:30px;font-weight:800;letter-spacing:.08em}
.sg{display:flex;gap:12px}
.sg i{flex:1;height:62px;border-radius:12px}
.n{position:absolute;left:64px;right:64px;top:1190px;font-size:33px;line-height:1.35;color:#374151}
.foot{color:#111827}''',
'<div class="top"></div><div class="k">FOR PARENTS</div><h1>Hours studied,<br>nothing stuck?</h1>'+
meter(490,'Practice testing',5,'#15803D','HIGH')+meter(650,'Spacing it out',5,'#15803D','HIGH')+meter(850,'Rereading notes',1,'#DC2626','LOW')+meter(1010,'Highlighting',1,'#DC2626','LOW')+
'<div class="n">Utility ratings from a 2013 review of study techniques by Dunlosky and colleagues. Bars show high or low, not exact scores.</div>'+FOOT)

# 6 signpost: which language
signs=[('AP CSA','Java (a subset)','#B45309','r'),('AP CSP','No set language','#1D4ED8','l'),('IGCSE 0478','Mostly pseudocode','#15803D','r'),('IB CS','Teacher chooses','#7C3AED','l')]
sh=''
for i,(e,v,c,d) in enumerate(signs):
    y=480+i*188
    if d=='r': sh+='<div class="sg" style="top:%dpx;left:230px;background:%s;clip-path:polygon(0 0,91%% 0,100%% 50%%,91%% 100%%,0 100%%);padding-left:44px"><small>%s</small><b>%s</b></div>'%(y,c,e,v)
    else: sh+='<div class="sg" style="top:%dpx;left:90px;background:%s;clip-path:polygon(9%% 0,100%% 0,100%% 100%%,9%% 100%%,0 50%%);padding-left:100px"><small>%s</small><b>%s</b></div>'%(y,c,e,v)
P['lang-signpost']=('''body{background:linear-gradient(#BAE6FD 0 1290px,#86A36B 1290px);color:#0C4A6E}
.k{color:#0369A1}
h1{top:130px;font-size:96px}
.pole{position:absolute;left:478px;width:44px;top:430px;height:870px;background:#78716C;border-radius:22px 22px 0 0}
.sg{position:absolute;width:680px;height:160px;color:#fff;display:flex;flex-direction:column;justify-content:center}
.sg small{font-size:30px;letter-spacing:.12em;font-weight:800;opacity:.85}
.sg b{font-size:50px;font-weight:800}
.n{position:absolute;left:64px;right:64px;top:1315px;font-size:32px;line-height:1.3;color:#14210C;text-align:center}
.foot{color:#14210C;bottom:30px}''',
'<div class="k">PYTHON OR JAVA?</div><h1>Your exam points<br>the way</h1><div class="pole"></div>'+sh+
'<div class="n">My advice for beginners: Python first, unless you are heading into AP CSA.</div>'+FOOT)

# 7 Gantt chart: Security+ 8 weeks
g=[(1,1,'General Security Concepts','12%','#38BDF8'),(2,3,'Threats, Vulnerabilities, Mitigations','22%','#F87171'),(4,4,'Security Architecture','18%','#A78BFA'),(5,6,'Security Operations','28%','#FBBF24'),(7,7,'Program Management','20%','#34D399'),(8,8,'Timed practice, weak spots','','#F472B6')]
gh=''.join('<div class="wk" style="left:%dpx">W%d</div><div class="col" style="left:%dpx"></div>'%(64+i*109,i+1,64+i*109) for i in range(8))
for n,(a,b,t,w,c) in enumerate(g):
    y=490+n*124
    gh+='<div class="lb" style="top:%dpx;%s">%s <b style="color:%s">%s</b></div><div class="br" style="top:%dpx;left:%dpx;width:%dpx;background:%s"></div>'%(y,'text-align:right' if a>4 else 'left:%dpx'%(64+(a-1)*109),t,c,w,y+46,68+(a-1)*109,(b-a+1)*109-8,c)
P['secplus-gantt']=('''body{background:#0B1120;color:#fff}
.k{color:#67E8F9}
h1{top:130px;font-size:96px}
.wk{position:absolute;top:420px;width:109px;text-align:center;font-weight:800;font-size:30px;color:#94A3B8}
.col{position:absolute;top:470px;height:760px;width:109px;border-left:2px solid #1E293B}
.lb{position:absolute;left:64px;right:64px;font-size:31px;white-space:nowrap}
.br{position:absolute;height:52px;border-radius:14px}
.n{position:absolute;left:64px;right:64px;top:1260px;font-size:33px;line-height:1.35;color:#CBD5E1}
.foot{color:#fff}''',
'<div class="k">COMPTIA SECURITY+ SY0-701</div><h1>8-week study<br>timeline</h1>'+gh+
'<div class="n">My suggested plan, not CompTIA\'s: 8 to 10 hours a week with some IT background. Percentages are exam domain weights.</div>'+FOOT)

names=list(P)
os.makedirs(OUT,exist_ok=True)
for n in names:
    css,body=P[n]
    open(OUT+n+'.html','w').write(H%(F,F,css,body))
json.dump(names,open(OUT+'list.json','w'))
print(names)
