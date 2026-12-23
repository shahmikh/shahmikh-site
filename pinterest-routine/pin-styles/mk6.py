import json,os
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
F='file://'+R+'/public/fonts/'
OUT=os.environ.get('OUT','/home/claude/pins8/')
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

# 1 terminal: Packet Tracer lab order
labs=[('1','addressing + subnetting'),('2','vlans + trunks'),('3','static routes'),('4','single-area ospf'),('5','acls + nat')]
P['pt-terminal']=("""body{background:#020617;color:#E2E8F0}
.k{color:#4ADE80}
h1{top:130px;font-size:92px;color:#fff}
.tw{position:absolute;left:64px;right:64px;top:420px;height:820px;background:#0F172A;border-radius:22px;border:3px solid #334155;overflow:hidden}
.tb{height:62px;background:#1E293B;display:flex;align-items:center;padding:0 24px;gap:14px;font-size:26px;color:#94A3B8}
.tb i{width:20px;height:20px;border-radius:50%;display:block}
.ln{position:absolute;left:40px;right:40px;font-size:37px;white-space:nowrap}
.g{color:#4ADE80}.y{color:#FACC15}.c{color:#67E8F9}.d{color:#64748B}
.n{position:absolute;left:64px;right:64px;top:1285px;font-size:32px;line-height:1.35;color:#CBD5E1}
.foot{color:#fff}""",
'<div class="k">CISCO CCNA PACKET TRACER</div><h1>What to practise<br>first</h1><div class="tw"><div class="tb"><i style="background:#F87171"></i><i style="background:#FBBF24"></i><i style="background:#4ADE80"></i>&nbsp; labs.sh</div>'
'<div class="ln m" style="top:100px"><span class="g">$</span> ls ./labs --order</div>'+
''.join('<div class="ln m" style="top:%dpx"><span class="y">lab%s</span> <span class="d">&rarr;</span> <span class="c">%s</span></div>'%(190+i*100,a,b) for i,(a,b) in enumerate(labs))+
'<div class="ln m" style="top:720px"><span class="g">$</span> <span class="d">_</span></div></div>'
'<div class="n">Build one small network and keep extending it. The order is my recommendation, not an official Cisco one.</div>'+FOOT)

# 2 flashcards: array vs ArrayList
P['array-flashcards']=("""body{background:#FEF3C7;color:#1C1917}
.k{color:#B45309}
h1{top:130px;font-size:96px}
.cd{position:absolute;left:110px;right:110px;height:380px;border-radius:36px;padding:44px 50px;display:flex;flex-direction:column;justify-content:center;box-shadow:0 16px 0 rgba(0,0,0,.14)}
.cd small{font-size:28px;letter-spacing:.14em;margin-bottom:18px;display:block}
.cd b{font-size:56px;font-weight:800;line-height:1.12}
.arr{position:absolute;left:0;right:0;top:880px;text-align:center;font-size:64px}
.n{position:absolute;left:64px;right:64px;top:1295px;font-size:34px;line-height:1.35;text-align:center}
.foot{color:#1C1917}""",
'<div class="k">AP COMPUTER SCIENCE A</div><h1>Array or<br>ArrayList?</h1>'
'<div class="cd" style="top:400px;background:#fff;border:6px solid #1C1917;transform:rotate(-2deg)"><small style="color:#B45309">QUESTION</small><b>Will elements be added or removed?</b></div>'
'<div class="arr">&#8595; flip</div>'
'<div class="cd" style="top:960px;height:300px;background:#1D4ED8;color:#fff;transform:rotate(2deg)"><small style="color:#BFDBFE">ANSWER</small><b>Yes: use an ArrayList.<br>No, fixed size: an array.</b></div>'
'<div class="n">When the exam question hands you a type, use it as given.</div>'+FOOT)

# 3 chat thread: Java exception
msgs=[('l','My Java program crashed. What does this mean?'),('c','Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3'),('r','Start with that first line. It is the exception type.'),('r','Index 3 in an array of length 3? Only positions 0, 1 and 2 exist.'),('l','Then which line do I open?'),('r','The first line of the trace that names your own file.')]
ys=[420,560,740,900,1060,1170]
P['java-chat']=("""body{background:#EEF2FF;color:#0F172A}
.k{color:#4338CA}
h1{top:130px;font-size:90px}
.b{position:absolute;max-width:700px;padding:26px 34px;border-radius:40px;font-size:35px;line-height:1.25;font-weight:700}
.l{left:64px;background:#fff;border-bottom-left-radius:10px;border:3px solid #C7D2FE}
.r{right:64px;background:#4338CA;color:#fff;border-bottom-right-radius:10px}
.c{left:64px;background:#1E1B4B;color:#A5B4FC;border-bottom-left-radius:10px;font-family:ui-monospace,Menlo,monospace;font-size:28px;font-weight:700;max-width:760px;word-break:break-word}
.foot{color:#0F172A}""",
'<div class="k">JAVA DEBUGGING FOR BEGINNERS</div><h1>Read the error<br>first</h1>'+
''.join('<div class="b %s" style="top:%dpx">%s</div>'%(c,y,t) for (c,t),y in zip(msgs,ys))+FOOT)

# 4 quadrant: SOC vs cloud
P['soc-quadrant']=("""body{background:#111827;color:#fff}
.k{color:#FCA5A5}
h1{top:130px;font-size:90px}
.q{position:absolute;width:400px;height:330px;border-radius:30px;padding:30px 32px;display:flex;flex-direction:column;justify-content:center}
.q small{font-size:25px;letter-spacing:.12em;opacity:.8;margin-bottom:12px}
.q b{overflow-wrap:anywhere;font-size:35px;font-weight:800;line-height:1.14}
.hd{position:absolute;top:410px;width:400px;text-align:center;font-size:40px;font-weight:800}
.rl{position:absolute;left:12px;width:70px;font-size:26px;letter-spacing:.1em;color:#94A3B8;transform:rotate(-90deg);transform-origin:left top;white-space:nowrap;font-weight:800}
.n{position:absolute;left:64px;right:64px;top:1245px;font-size:33px;line-height:1.35;color:#CBD5E1}
.foot{color:#fff}""",
'<div class="k">CYBERSECURITY CAREERS</div><h1>SOC analyst or<br>cloud security?</h1>'
'<div class="hd" style="left:64px;color:#FCA5A5">SOC analyst</div><div class="hd" style="left:536px;color:#7DD3FC">Cloud security</div>'
'<div class="rl" style="top:880px">MAIN MODE</div><div class="rl" style="top:1210px;display:none"></div>'
'<div class="q" style="left:64px;top:480px;background:#7F1D1D"><small>MAIN MODE</small><b>React: triage alerts, investigate, escalate</b></div>'
'<div class="q" style="left:536px;top:480px;background:#0C4A6E"><small>MAIN MODE</small><b>Build: fix misconfigurations, automate checks</b></div>'
'<div class="q" style="left:64px;top:830px;background:#991B1B"><small>TYPICAL QUESTION</small><b>"Is this login a real attacker?"</b></div>'
'<div class="q" style="left:536px;top:830px;background:#075985"><small>TYPICAL QUESTION</small><b>"Why can this role reach that storage bucket?"</b></div>'
'<div class="n">Employers split the work differently, so read the job description, not just the title.</div>'+FOOT)
P['soc-quadrant']=(P['soc-quadrant'][0].replace('.hd{position:absolute;top:410px;width:400px','.hd{position:absolute;top:405px;width:440px;line-height:1.1'),P['soc-quadrant'][1].replace('<div class="rl" style="top:880px">MAIN MODE</div>',''))

# 5 blueprint: Java class diagram
P['java-blueprint']=("""body{background:#1E3A8A;color:#fff;background-image:linear-gradient(rgba(255,255,255,.12) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.12) 2px,transparent 2px);background-size:50px 50px}
.k{color:#BFDBFE}
h1{top:130px;font-size:92px}
.cl{position:absolute;border:4px solid #fff;background:#1E3A8A}
.cl .t{background:#fff;color:#1E3A8A;font-weight:800;text-align:center;padding:10px;font-size:38px}
.cl div:not(.t){padding:10px 18px;font-size:27px;font-family:ui-monospace,Menlo,monospace;font-weight:800;border-top:2px solid #93C5FD}
.ar{position:absolute;border-left:4px solid #fff}
.tr{position:absolute;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-bottom:34px solid #fff}
.n{position:absolute;left:64px;right:64px;top:1230px;font-size:33px;line-height:1.35;color:#DBEAFE}
.foot{color:#fff}""",
'<div class="k">JAVA OOP BLUEPRINT</div><h1>Classes and<br>inheritance</h1>'
'<div class="cl" style="left:280px;width:440px;top:430px"><div class="t">Shape</div><div>- name</div><div>+ area()</div><div>+ describe()</div></div>'
'<div class="tr" style="left:478px;top:660px"></div><div class="ar" style="left:500px;top:694px;height:70px"></div>'
'<div style="position:absolute;left:250px;right:250px;top:762px;border-top:4px solid #fff"></div>'
'<div class="ar" style="left:250px;top:762px;height:60px"></div><div class="ar" style="left:750px;top:762px;height:60px"></div>'
'<div class="cl" style="left:64px;width:370px;top:822px"><div class="t">Circle</div><div>- radius</div><div>+ area()</div></div>'
'<div class="cl" style="left:566px;width:370px;top:822px"><div class="t">Rectangle</div><div>- width, height</div><div>+ area()</div></div>'
'<div class="n" style="top:1120px">extends: a subclass inherits public and protected members, not private ones and not constructors. @Override lets the compiler check your method.</div>'+FOOT)

# 6 departure board
rows=[('17 NOV 2026','SY0-801','LAUNCHED','Security+ new exam','#4ADE80'),('11 JUN 2027','SY0-701','RETIRES','Security+, English','#F87171'),('2 FEB 2027','CCNA v1.1','LAST TEST','Cisco CCNA','#FBBF24'),('3 FEB 2027','CCNA v2.0','STARTS','Cisco CCNA','#4ADE80')]
P['exam-board']=("""body{background:#09090B;color:#FACC15}
.k{color:#A1A1AA}
h1{top:130px;font-size:92px;color:#fff}
.hh{position:absolute;left:64px;right:64px;top:430px;display:flex;font-size:25px;letter-spacing:.14em;color:#71717A;border-bottom:3px solid #27272A;padding-bottom:12px}
.rw{position:absolute;left:64px;right:64px;height:170px;background:#18181B;border-radius:16px;display:flex;align-items:center;padding:0 28px;border-bottom:6px solid #09090B}
.rw div{font-family:ui-monospace,Menlo,monospace;font-weight:800}
.d{width:250px;font-size:34px}.e{width:230px;font-size:38px;color:#fff}.s{flex:1;font-size:34px;text-align:right}
.rw small{display:block;font-size:22px;color:#A1A1AA;margin-top:6px;font-family:J,sans-serif;font-weight:700}
.n{position:absolute;left:64px;right:64px;top:1250px;font-size:32px;line-height:1.35;color:#D4D4D8}
.foot{color:#fff}""",
'<div class="k">CERT EXAM CHANGES</div><h1>Check the exam<br>version</h1><div class="hh"><span style="width:278px">DATE</span><span style="width:230px">EXAM</span><span>STATUS</span></div>'+
''.join('<div class="rw" style="top:%dpx"><div class="d">%s</div><div class="e">%s<small>%s</small></div><div class="s" style="color:%s">%s</div></div>'%(480+i*190,d,e,sub,c,s) for i,(d,e,s,sub,c) in enumerate(rows))+
'<div class="n">Dates as cited on shahmikh.com. Check the official page before you book.</div>'+FOOT)

# 7 report card: AP CSP written responses
pr=[('1','Program design, function and purpose','Example output + what it shows'),('2(a)','Algorithm development','Name the Boolean expression'),('2(b)','Errors and testing','A change that causes a logic error'),('2(c)','Data and procedural abstraction','What changes if items are added to the list')]
P['csp-scorecard']=("""body{background:#ECFDF5;color:#052E16}
.k{color:#047857}
h1{top:130px;font-size:92px}
.pp{position:absolute;left:64px;right:64px;top:420px;height:790px;background:#fff;border-radius:26px;border:5px solid #052E16;overflow:hidden}
.hd{height:70px;background:#052E16;color:#BBF7D0;display:flex;align-items:center;padding:0 30px;font-size:26px;letter-spacing:.12em}
.hd span:first-child{width:150px}.hd span:nth-child(2){flex:1}
.r{height:152px;display:flex;align-items:center;padding:0 30px;border-bottom:3px solid #D1FAE5}
.r .p{width:110px;font-size:46px;font-weight:800;color:#047857}
.r .t{flex:1;font-size:33px;font-weight:800;line-height:1.15}
.r .t small{display:block;font-size:26px;color:#4B5563;margin-top:6px;font-weight:700}
.r .s{width:110px;height:110px;border-radius:50%;border:6px solid #047857;color:#047857;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800;transform:rotate(-8deg)}
.tt{display:flex;justify-content:space-between;padding:0 30px;height:70px;align-items:center;font-size:36px;font-weight:800;background:#D1FAE5}
.n{position:absolute;left:64px;right:64px;top:1250px;font-size:33px;line-height:1.35}
.foot{color:#052E16}""",
'<div class="k">AP CSP CREATE TASK</div><h1>4 prompts,<br>1 point each</h1><div class="pp"><div class="hd"><span>PROMPT</span><span>TOPIC</span><span>SCORE</span></div>'+
''.join('<div class="r"><div class="p">%s</div><div class="t">%s<small>%s</small></div><div class="s">1 pt</div></div>'%(a,b,c) for a,b,c in pr)+
'<div class="tt"><span>Written responses</span><span>4 points</span></div></div>'
'<div class="n">The Create task is 30% of your AP CSP score. Design your program backwards from these prompts.</div>'+FOOT)

names=list(P)
os.makedirs(OUT,exist_ok=True)
for n in names:
    css,body=P[n]
    open(OUT+n+'.html','w').write(H%(F,F,css,body))
json.dump(names,open(OUT+'list.json','w'))
print(names)
