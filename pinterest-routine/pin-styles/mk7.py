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


# 1 podium: AP CSP MC weights
P['csp-podium']=("""body{background:#312E81;color:#fff;background-image:radial-gradient(circle at 50% 30%,#4F46E5 0,#312E81 70%)}
.k{color:#C7D2FE}
h1{top:130px;font-size:90px}
.pd{position:absolute;bottom:420px;width:290px;border-radius:24px 24px 0 0;display:flex;flex-direction:column;align-items:center;padding-top:26px;text-align:center}
.pd .r{font-size:90px;font-weight:800;line-height:1}
.pd .p{font-size:46px;font-weight:800;margin-top:10px}
.lb{position:absolute;width:300px;text-align:center;font-size:32px;font-weight:800;line-height:1.15}
.n{position:absolute;left:64px;right:64px;top:1150px;font-size:33px;line-height:1.35;color:#E0E7FF;text-align:center}
.foot{color:#fff}""",
'<div class="k">AP CSP MULTIPLE CHOICE</div><h1>The 3 biggest<br>topics</h1>'
'<div class="lb" style="left:55px;top:650px;color:#FDE68A">Impact of Computing</div><div class="pd" style="left:60px;height:330px;background:#6366F1"><div class="r">2</div><div class="p">21-26%</div></div>'
'<div class="lb" style="left:350px;top:465px;color:#FDE68A">Algorithms and Programming</div><div class="pd" style="left:355px;height:510px;background:#F59E0B;color:#1E1B4B"><div class="r">1</div><div class="p">30-35%</div></div>'
'<div class="lb" style="left:645px;top:770px;color:#FDE68A">Data</div><div class="pd" style="left:650px;height:250px;background:#818CF8"><div class="r">3</div><div class="p">17-22%</div></div>'
'<div class="n">Share of the 70-question multiple-choice section, by big idea. Spend your practice time to match.</div>'+FOOT)

# 2 progress ring: IGCSE paper 1
P['paper1-ring']=("""body{background:#FFF7ED;color:#431407}
.k{color:#C2410C}
h1{top:130px;font-size:92px}
.ring{position:absolute;left:230px;top:430px;width:540px;height:540px;border-radius:50%;background:conic-gradient(#EA580C 0 50%,#FED7AA 50% 100%)}
.ring:after{content:"";position:absolute;inset:70px;border-radius:50%;background:#FFF7ED}
.ct{position:absolute;left:230px;width:540px;top:575px;text-align:center}
.ct b{display:block;font-size:170px;font-weight:800;line-height:1}
.ct span{font-size:27px;font-weight:800;color:#C2410C}
.ch{position:absolute;top:1030px;height:130px;border-radius:24px;background:#fff;border:4px solid #431407;display:flex;align-items:center;justify-content:center;text-align:center;font-size:34px;font-weight:800;line-height:1.1;padding:0 12px}
.n{position:absolute;left:64px;right:64px;top:1215px;font-size:32px;line-height:1.35;text-align:center}
.foot{color:#431407}""",
'<div class="k">IGCSE COMPUTER SCIENCE 0478</div><h1>Paper 1 is half<br>your grade</h1><div class="ring"></div><div class="ct"><b>50%</b><span>OF THE QUALIFICATION</span></div>'
'<div class="ch" style="left:64px;width:280px">75 marks</div><div class="ch" style="left:360px;width:280px">1 h 45 min</div><div class="ch" style="left:656px;width:280px">No calculator</div>'
'<div class="n">Paper 1 is Computer Systems, Topics 1 to 6. Binary and hex have to be done by hand.</div>'+FOOT)

# 3 ID card: AI Explorers
P['kids-idcard']=("""body{background:#0F766E;color:#042F2E}
.k{color:#99F6E4}
h1{top:130px;font-size:90px;color:#fff}
.id{position:absolute;left:110px;right:110px;top:410px;height:780px;background:#fff;border-radius:40px;box-shadow:0 18px 0 rgba(0,0,0,.25);overflow:hidden}
.id .hd{height:120px;background:#042F2E;color:#5EEAD4;display:flex;align-items:center;justify-content:center;font-size:34px;letter-spacing:.2em;font-weight:800}
.ph{position:absolute;left:50px;top:170px;width:230px;height:280px;background:#CCFBF1;border-radius:22px;border:5px dashed #0F766E;display:flex;align-items:center;justify-content:center;font-size:30px;text-align:center;color:#0F766E;font-weight:800}
.nm{position:absolute;left:320px;right:40px;top:170px;font-size:62px;font-weight:800;line-height:1.02}
.nm small{display:block;font-size:26px;letter-spacing:.14em;color:#0F766E;margin-bottom:8px}
.rw{position:absolute;left:50px;right:50px;font-size:34px;font-weight:800;border-top:3px solid #CCFBF1;padding-top:16px;display:flex;justify-content:space-between}
.rw span:first-child{color:#0F766E;font-size:26px;letter-spacing:.12em;padding-top:6px}
.bar{position:absolute;left:0;right:0;bottom:0;height:60px;background:repeating-linear-gradient(90deg,#042F2E 0 6px,#fff 6px 14px,#042F2E 14px 18px,#fff 18px 22px)}
.n{position:absolute;left:64px;right:64px;top:1260px;font-size:32px;line-height:1.35;color:#CCFBF1;text-align:center}
.foot{color:#fff}""",
'<div class="k">FOR CHILDREN AGED 10 TO 14</div><h1>AI Explorers<br>ID card</h1><div class="id"><div class="hd">LIVE AI CLASS PASS</div><div class="ph">your child<br>here</div>'
'<div class="nm"><small>MEMBER</small>AI<br>Explorer</div>'
'<div class="rw" style="top:470px"><span>PLAN</span><span>8 weeks</span></div>'
'<div class="rw" style="top:545px"><span>LIVE CLASS</span><span>60 min weekly</span></div>'
'<div class="rw" style="top:620px"><span>GROUP SIZE</span><span>up to 6 children</span></div>'
'<div class="rw" style="top:740px;display:none"></div><div class="bar"></div></div>'
'<div class="n">A real project every week, a showcase in week 8 and a certificate of completion.</div>'+FOOT)

# 4 browser tabs: print vs return
P['py-browser']=("""body{background:#E5E7EB;color:#111827}
.k{color:#4B5563}
h1{top:130px;font-size:88px}
.w{position:absolute;left:50px;right:50px;top:410px;height:850px;background:#fff;border-radius:22px;border:4px solid #111827;overflow:hidden}
.tabs{height:78px;background:#D1D5DB;display:flex;align-items:flex-end;padding:0 18px;gap:8px}
.tab{height:62px;width:270px;background:#9CA3AF;border-radius:16px 16px 0 0;display:flex;align-items:center;padding:0 20px;font-size:26px;font-weight:800;color:#374151}
.tab.on{background:#fff;color:#111827}
.ad{height:80px;background:#fff;border-bottom:3px solid #E5E7EB;display:flex;align-items:center;padding:0 24px}
.ad div{flex:1;white-space:nowrap;background:#F3F4F6;border-radius:40px;padding:12px 22px;font-size:23px;color:#4B5563;font-weight:700}
.cb{position:absolute;left:36px;right:36px;font-family:ui-monospace,Menlo,monospace;font-weight:800;font-size:35px;line-height:1.35;border-radius:16px;padding:22px 28px}
.o{background:#111827;color:#4ADE80}
.n{position:absolute;left:64px;right:64px;top:1290px;font-size:32px;line-height:1.35}
.foot{color:#111827}""",
'<div class="k">PYTHON FUNCTIONS FOR BEGINNERS</div><h1>print or<br>return?</h1><div class="w"><div class="tabs"><div class="tab on">print vs return</div><div class="tab">None</div><div class="tab">local</div></div>'
'<div class="ad"><div>shahmikh.com/blog-python-functions-parameters-return</div></div>'
'<div class="cb" style="top:200px;background:#EEF2FF;color:#3730A3">def show_area(width, height):<br>&nbsp;&nbsp;&nbsp;&nbsp;print(width * height)<br><br>result = show_area(3, 4)<br>print(result)</div>'
'<div class="cb o" style="top:530px;font-size:38px">12<br>None</div>'
'<div class="cb" style="top:715px;background:#FEF3C7;color:#78350F;font-family:J,sans-serif;font-size:31px;line-height:1.3">print shows a value. return hands it back to the code that called the function.</div></div>'
'<div class="n">No return statement means the function returns None. Predict the output first, then run it.</div>'+FOOT)

# 5 metro line: loop trace
st=[('First pass','i = 0: is arr[0] fine?'),('Last pass','i = length - 1: still inside?'),('The pass that should not happen','i = length: must not run'),('Empty array','length 0: does the loop skip?')]
P['loop-metro']=("""body{background:#F0FDF4;color:#14532D}
.k{color:#15803D}
h1{top:130px;font-size:90px}
.ln{position:absolute;left:150px;top:470px;width:14px;height:690px;background:#16A34A;border-radius:7px}
.s{position:absolute;left:100px;right:64px;font-size:40px;font-weight:800;line-height:1.1}
.s i{position:absolute;left:0;top:-4px;width:114px;height:114px;border-radius:50%;background:#fff;border:14px solid #16A34A;display:block;transform:scale(.45);transform-origin:left top;margin-left:0}
.s .t{margin-left:140px;display:block}
.s small{display:block;margin-top:10px;font-size:31px;color:#166534;font-weight:700;font-family:ui-monospace,Menlo,monospace}
.n{position:absolute;left:64px;right:64px;top:1230px;font-size:32px;line-height:1.35}
.foot{color:#14532D}""",
'<div class="k">JAVA ARRAY LOOPS</div><h1>Trace 4 stops<br>in every loop</h1><div class="ln"></div>'+
''.join('<div class="s" style="top:%dpx"><i style="%s"></i><span class="t">%s<small>%s</small></span></div>'%(465+k*185,'border-color:#DC2626' if k==2 else '',a,b) for k,(a,b) in enumerate(st))+
'<div class="n">For length n, valid indexes are 0 to n - 1, so the condition is i &lt; arr.length, not i &lt;= arr.length.</div>'+FOOT)

# 6 trading card: IB IA
stats=[('A  Problem specification',4,4),('B  Planning',4,4),('C  System overview',6,6),('D  Development',12,12),('E  Evaluation',4,4)]
P['ia-card']=("""body{background:#1F2937;color:#111827;background-image:radial-gradient(circle at 50% 35%,#374151,#111827 75%)}
.k{color:#FCD34D}
h1{top:130px;font-size:88px;color:#fff}
.cd{position:absolute;left:100px;right:100px;top:380px;height:850px;border-radius:36px;background:linear-gradient(160deg,#FDE68A,#F59E0B);padding:22px;box-shadow:0 20px 0 rgba(0,0,0,.4)}
.in{height:100%;background:#FFFBEB;border-radius:22px;border:5px solid #92400E;padding:26px 34px;position:relative}
.tt{display:flex;justify-content:space-between;align-items:center;font-size:44px;font-weight:800}
.tt span{font-size:30px;background:#92400E;color:#fff;border-radius:14px;padding:6px 16px}
.sub{font-size:26px;letter-spacing:.12em;color:#92400E;margin:6px 0 20px;font-weight:800}
.st{display:flex;align-items:center;height:96px;font-size:31px;font-weight:800;border-top:3px solid #FDE68A}
.st .l{width:370px;font-size:29px}.st .b{flex:1;height:30px;background:#FDE68A;border-radius:15px;overflow:hidden}
.st .b i{display:block;height:100%;background:#B45309}
.st .v{width:60px;text-align:right}
.ft{position:absolute;left:34px;right:34px;bottom:26px;font-size:28px;line-height:1.3;color:#78350F;border-top:3px solid #FDE68A;padding-top:12px}
.n{position:absolute;left:64px;right:64px;top:1290px;font-size:30px;line-height:1.3;color:#E5E7EB;text-align:center}
.foot{color:#fff}""",
'<div class="k">IB COMPUTER SCIENCE IA 2027</div><h1>Where the<br>30 marks are</h1><div class="cd"><div class="in"><div class="tt">The IA<span>30 MARKS</span></div><div class="sub">COMPUTATIONAL SOLUTION</div>'+
''.join('<div class="st"><div class="l">%s</div><div class="b"><i style="width:%d%%"></i></div><div class="v">%d</div></div>'%(a,b*100//12,b) for a,b,_ in stats)+
'<div class="ft">35 recommended hours. Weighting: 30% of the grade at SL, 20% at HL.</div></div></div>'
'<div class="n">Development is 12 of 30 marks. Write success criteria you can test before you write code.</div>'+FOOT)

# 7 stopwatch
P['csp-stopwatch']=("""body{background:#FEF2F2;color:#450A0A}
.k{color:#B91C1C}
h1{top:130px;font-size:90px}
.sw{position:absolute;left:210px;top:450px;width:580px;height:580px;border-radius:50%;background:#fff;border:22px solid #B91C1C;box-shadow:0 14px 0 rgba(0,0,0,.15)}
.sw:before{content:"";position:absolute;left:230px;top:-90px;width:60px;height:60px;background:#B91C1C;border-radius:10px}
.tk{position:absolute;left:50%;top:50%;width:6px;height:250px;margin-left:-3px;margin-top:-250px;background:#B91C1C;transform-origin:50% 250px}
.hd{position:absolute;left:50%;top:50%;width:14px;height:210px;margin-left:-7px;margin-top:-210px;background:#450A0A;border-radius:7px;transform-origin:50% 210px;transform:rotate(300deg)}
.wd{position:absolute;left:0;right:0;top:225px;text-align:center;font-size:150px;font-weight:800;line-height:1}
.wd+.u{position:absolute;left:0;right:0;top:390px;text-align:center;font-size:34px;font-weight:800;color:#B91C1C;letter-spacing:.1em}
.ch{position:absolute;top:1100px;height:130px;border-radius:24px;background:#B91C1C;color:#fff;display:flex;align-items:center;justify-content:center;text-align:center;font-size:36px;font-weight:800;line-height:1.1}
.n{position:absolute;left:64px;right:64px;top:1265px;font-size:32px;line-height:1.35;text-align:center}
.foot{color:#450A0A}""",
'<div class="k">AP CSP MULTIPLE CHOICE</div><h1>70 questions,<br>120 minutes</h1><div class="sw"><div class="hd"></div><div class="wd" style="font-size:130px;top:260px">&lt; 2</div><div class="u" style="top:410px">MINUTES EACH</div></div>'
'<div class="ch" style="left:64px;width:430px">70% of your<br>exam score</div><div class="ch" style="left:506px;width:430px;background:#450A0A">Slow code tracing<br>costs you time</div>'
'<div class="n">Time yourself in practice. The Create task and written responses are the other 30%.</div>'+FOOT)
names=list(P)
os.makedirs(OUT,exist_ok=True)
for n in names:
    css,body=P[n]
    open(OUT+n+'.html','w').write(H%(F,F,css,body))
json.dump(names,open(OUT+'list.json','w'))
print(names)
