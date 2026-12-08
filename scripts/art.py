import os, random, html, re
os.makedirs("assets", exist_ok=True)
random.seed(7)
F="font-family:'Segoe UI',Ubuntu,Helvetica,Arial,sans-serif"
M="font-family:ui-monospace,SFMono-Regular,Consolas,monospace"
def svg(w,h,body,css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#58a6ff"/><stop offset=".5" stop-color="#bc8cff"/><stop offset="1" stop-color="#f778ba"/></linearGradient>
<radialGradient id="o"><stop offset="0" stop-color="#8957e5" stop-opacity=".5"/><stop offset="1" stop-color="#8957e5" stop-opacity="0"/></radialGradient></defs>
<style>text{{{F}}}.m{{{M}}}{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
{body}</svg>'''
LIGHT={"#0d1117":"#ffffff","#161b22":"#f6f8fa","#30363d":"#d0d7de","#58a6ff":"#0969da","#bc8cff":"#8250df","#f778ba":"#bf3989","#3fb950":"#1a7f37",
"#c9d1d9":"#424a53","#9da7b3":"#59636e","#f0f6fc":"#1f2328","#e6edf3":"#1f2328","#79c0ff":"#0550ae","#a5b4fc":"#8c7ae6","#8957e5":"#c297ff"}
def w(n,s):
    open("assets/"+n.replace(".svg","-dark.svg"),"w").write(s)
    open("assets/"+n.replace(".svg","-light.svg"),"w").write(re.sub("|".join(LIGHT),lambda m:LIGHT[m[0]],s))

# header
stars="".join(f'<circle class="s" cx="{random.randint(12,888)}" cy="{random.randint(12,268)}" r="{random.choice([1,1.4,2])}" fill="#a5b4fc" style="animation-delay:{random.random()*4:.1f}s"/>' for _ in range(55))
roles=["Building AI-powered applications","Exploring Agentic AI and LLM security","Developing full stack applications"]
rt="".join(f'<text class="m r" x="450" y="213" text-anchor="middle" font-size="18" fill="#79c0ff" style="animation-delay:{i*3}s">&gt; {t}_</text>' for i,t in enumerate(roles))
w("header.svg",svg(900,280,f'''<rect x=".5" y=".5" width="899" height="279" rx="18" fill="#0d1117" stroke="#30363d"/>
<circle class="a" cx="160" cy="60" r="220" fill="url(#o)"/><circle class="b" cx="760" cy="240" r="220" fill="url(#o)"/>{stars}
<text x="450" y="112" text-anchor="middle" font-size="52" font-weight="700" fill="url(#g)">Hi, I'm Anirudh</text>
<text x="450" y="154" text-anchor="middle" font-size="19" fill="#c9d1d9">Software Engineering · AI &amp; ML · Agentic AI</text>{rt}''',
""".s{animation:tw 4s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}
.a{animation:d 12s ease-in-out infinite alternate}.b{animation:d 15s ease-in-out infinite alternate-reverse}@keyframes d{to{transform:translate(90px,20px)}}
.r{opacity:0;animation:c 9s infinite}@keyframes c{0%{opacity:0}4%,29%{opacity:1}33%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.r:first-of-type{opacity:1}}"""))

def card(file,title,sub,lines,tags,color):
    b=f'<rect x="1" y="1" width="438" height="208" rx="14" fill="#161b22" stroke="#30363d"/><rect class="e" x="1" y="1" width="438" height="208" rx="14" fill="none" stroke="{color}" stroke-width="2" pathLength="100"/>'
    b+=f'<circle class="p" cx="28" cy="34" r="6" fill="{color}"/><text x="44" y="41" font-size="21" font-weight="700" fill="#f0f6fc">{title}</text>'
    b+=f'<text x="22" y="68" font-size="13" fill="{color}">{sub}</text>'
    for i,l in enumerate(lines): b+=f'<text x="22" y="{98+i*21}" font-size="13.5" fill="#9da7b3">{l}</text>'
    b+=f'<text class="m" x="22" y="188" font-size="12" fill="#79c0ff">{tags}</text>'
    w(file,svg(440,210,b,".e{stroke-dasharray:18 82;animation:run 6s linear infinite}@keyframes run{to{stroke-dashoffset:-100}}.p{animation:pl 2s ease-in-out infinite}@keyframes pl{50%{opacity:.3}}"))
card("sentinelmem.svg","SentinelMem","LLM agent memory security research · in progress",["Defenses against memory poisoning attacks","Memory provenance and trust mechanisms","Attack simulation and memory integrity"],"Python · RAG · FAISS · Agentic AI","#bc8cff")
card("qrng.svg","Quantum RNG","Published in IJSREM Vol. 10",["Quantum randomness using Qiskit Aer","FastAPI backend, Next.js frontend","Statistical analysis and visualization"],"Python · Qiskit · FastAPI · PostgreSQL","#58a6ff")
card("dogeshsignal.svg","DogeshSignal","AI-powered communication coach",["Identifies manipulation tactics in messages","Subscriptions with server-side pricing","HMAC webhook verification"],"React · Node.js · Supabase · Gemini","#3fb950")
card("mentormesh.svg","MentorMesh","Built during a 7-day hackathon",["City-first mentor discovery and matching","REST API with JWT authentication","AI features using the Claude API"],"FastAPI · React · Tailwind · PostgreSQL","#f778ba")

# stack marquee
rows=[["Python","Java","JavaScript","SQL","React","Next.js","Tailwind CSS","HTML5","CSS3"],
["FastAPI","Node.js","Express","REST APIs","PostgreSQL","Supabase","MongoDB","Git","GitHub Actions","VS Code"],
["Generative AI","RAG","LLM Security","Vector Databases","Qiskit","Agentic AI"]]
b='<rect x=".5" y=".5" width="899" height="169" rx="14" fill="#0d1117" stroke="#30363d"/>';css=""
for r,(items,col) in enumerate(zip(rows,["#bc8cff","#58a6ff","#3fb950"])):
    x=0;chips=[]
    while x<950:
        for t in items:
            wd=len(t)*8+34
            chips.append((x,wd,t));x+=wd+12
    total=x
    g="".join(f'<rect x="{c+o}" y="{18+r*48}" width="{wd}" height="36" rx="18" fill="#161b22" stroke="{col}" stroke-opacity=".5"/><text x="{c+o+wd/2}" y="{41+r*48}" text-anchor="middle" font-size="14" fill="#e6edf3">{html.escape(t)}</text>' for o in (0,total) for c,wd,t in chips)
    b+=f'<g class="r{r}">{g}</g>'
    css+=f".r{r}{{animation:m{r} {40+r*8}s linear infinite{' reverse' if r==1 else ''}}}@keyframes m{r}{{to{{transform:translateX(-{total}px)}}}}"
w("stack.svg",svg(900,170,b,css))
