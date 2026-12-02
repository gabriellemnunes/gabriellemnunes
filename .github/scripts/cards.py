import os, json, urllib.request, html
from pathlib import Path
from xml.etree import ElementTree
user=os.environ['GITHUB_REPOSITORY_OWNER']
def api(path):
 r=urllib.request.Request('https://api.github.com/'+path,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json'})
 with urllib.request.urlopen(r, timeout=30) as f:return json.load(f)
repos=[]
for p in range(1,101):
 batch=api(f'users/{user}/repos?per_page=100&page={p}');repos+=batch
 if len(batch)<100:break
repos=[r for r in repos if not r['fork']]
langs={}
for r in repos:
 for k,v in api('repos/'+r['full_name']+'/languages').items():langs[k]=langs.get(k,0)+v
cream='#F5DFC1'; gold='#D4A373'; bg='#0C1424'; colors=[cream,gold,'#A68A64','#98765B','#795548','#BBA58B']
def txt(x,y,s,size=15,color=cream):return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{html.escape(str(s))}</text>'
def svg(body):return '<svg xmlns="http://www.w3.org/2000/svg" width="460" height="220" viewBox="0 0 460 220"><rect width="460" height="220" fill="'+bg+'"/><g font-family="Verdana, sans-serif">'+body+'</g></svg>'
Path('assets').mkdir(exist_ok=True)
b=txt(24,34,'GitHub Stats',20,gold)
for i,(k,v) in enumerate([('Public repositories',len(repos)),('Total stars',sum(r['stargazers_count'] for r in repos)),('Total forks',sum(r['forks_count'] for r in repos)),('Followers',api('users/'+user)['followers'])]):b+=txt(24,76+i*34,k)+txt(235,76+i*34,v)
b+='<g transform="translate(315 75) scale(4)"><path fill="'+cream+'" d="M12 .75a11.25 11.25 0 0 0-3.56 21.92c.56.1.77-.24.77-.54v-2.1c-3.13.68-3.79-1.33-3.79-1.33-.51-1.3-1.25-1.65-1.25-1.65-1.02-.7.08-.69.08-.69 1.13.08 1.72 1.16 1.72 1.16 1 1.72 2.63 1.22 3.27.93.1-.73.39-1.22.71-1.5-2.5-.28-5.13-1.25-5.13-5.56 0-1.23.44-2.23 1.16-3.02-.12-.28-.5-1.43.11-2.98 0 0 .95-.3 3.1 1.15a10.8 10.8 0 0 1 5.64 0c2.15-1.46 3.1-1.15 3.1-1.15.61 1.55.23 2.7.11 2.98.72.79 1.16 1.79 1.16 3.02 0 4.32-2.63 5.27-5.14 5.55.4.35.76 1.03.76 2.08v3.11c0 .3.2.65.77.54A11.25 11.25 0 0 0 12 .75Z"/></g>'
Path('assets/github-stats.svg').write_text(svg(b), encoding='utf-8')
b=txt(24,34,'Most Used Languages',20,gold); total=sum(langs.values()) or 1; x=24
items=sorted(langs.items(),key=lambda kv:-kv[1]); top=items[:5]; rest=sum(v for _,v in items[5:]); top+= [('Other',rest)] if rest else []
for i,(k,v) in enumerate(top):
 w=412*v/total;b+=f'<rect x="{x}" y="56" width="{w}" height="9" fill="{colors[i]}"/>';x+=w
 xx=24+(i%2)*210; yy=100+(i//2)*36;b+=f'<circle cx="{xx+5}" cy="{yy-5}" r="5" fill="{colors[i]}"/>'+txt(xx+16,yy,f'{k} {v/total:.1%}',13)
Path('assets/github-languages.svg').write_text(svg(b), encoding='utf-8')

for card in ('github-stats.svg', 'github-languages.svg'):
 ElementTree.parse(Path('assets') / card)
