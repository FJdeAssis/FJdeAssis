"""Render the FJdeAssis profile from the existing GitHub daily data."""
from datetime import date
import json
from pathlib import Path

def render(data):
    days = data['days'][-28:]
    gold, white, muted = '#efc774', '#f4f1e8', '#bdb9b0'
    parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 714" width="1000" height="714" role="img" aria-labelledby="title desc">
<title id="title">Fernando Júnio · FJdeAssis</title>
<desc id="desc">Suporte de TI, infraestrutura e desenvolvimento. Projetos e contribuições recentes.</desc>
<defs>
<radialGradient id="light"><stop stop-color="#493115"/><stop offset="1" stop-color="#100f0d"/></radialGradient>
<linearGradient id="metal" x2="1" y2=".2"><stop stop-color="#cd9137"/><stop offset=".47" stop-color="#fff1c2"/><stop offset="1" stop-color="#e6ad4d"/></linearGradient>
<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" stroke="#efc774" opacity=".075" fill="none"/></pattern>
<style>text{font-family:Arial,sans-serif}.code{font-family:monospace;letter-spacing:1px}
@media(prefers-reduced-motion:no-preference){.orbit{animation:spin 18s linear infinite}.signal{animation:pulse 3s ease-in-out infinite alternate}}
@keyframes spin{to{stroke-dashoffset:-1170}}@keyframes pulse{to{opacity:.35}}</style>
</defs>
<rect width="1000" height="714" rx="16" fill="#090b0e"/>
<path d="M0 49H1000M282 49V714" stroke="#473a24"/>
<path d="M23 17l8 8-8 8m12 0h11" fill="none" stroke="#efc774" stroke-width="3"/>
<circle cx="823" cy="25" r="4" class="signal" fill="#efc774"/>
<rect x="302" y="69" width="678" height="226" rx="12" fill="url(#light)" stroke="#664e27"/>
<rect x="302" y="69" width="678" height="226" rx="12" fill="url(#grid)"/>
<circle cx="141" cy="146" r="72" fill="url(#light)" stroke="#67512e"/>
<circle cx="141" cy="146" r="65" stroke="url(#metal)" stroke-width="2" fill="none" stroke-dasharray="245 12 70 12 56 14"/>
<path d="M107 175v-56h47l-7 10h-29v13h21l-7 10h-14v23zM164 119h11v37q0 21-22 21h-18l7-10h11q11 0 11-11z" fill="url(#metal)"/>''']
    add = parts.append
    def label(x,y,s,size=16,color=white,bold=400,anchor='start',style=''):
        add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{anchor}" class="{style}">{s}</text>')
    def code(x,y,s,anchor='start'):
        label(x,y,s,14,gold,500,anchor,'code')
    def panel(x,y,w,h):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#111214" stroke="#4e4028"/>')
    code(60,30,'FJdeAssis  /  CYBER')
    code(976,30,'RIO DE JANEIRO','end')
    label(141,255,'Fernando Júnio',26,white,700,'middle')
    code(141,282,'@FJdeAssis','middle')
    for y,title,lines in [(340,'ATUAÇÃO',['Suporte de TI','Infraestrutura','Desenvolvimento']),(472,'FORMAÇÃO',['Gestão da Tecnologia','da Informação']),(576,'TECNOLOGIAS',['Python · Java · Kotlin','HTML · CSS · SQL','Git · Windows · Android'])]:
        add(f'<path d="M24 {y-27}h233" stroke="#393224"/>')
        code(24,y,title)
        for i,line in enumerate(lines):
            label(24,y+30+i*25,line,18)
    for angle in [-15,-9,0,9,15]:
        add(f'<g transform="rotate({angle} 641 182)"><ellipse cx="641" cy="182" rx="270" ry="72" fill="none" stroke="#c29042" opacity=".39"/>')
        if angle==-9:
            add('<ellipse class="orbit" cx="641" cy="182" rx="270" ry="72" fill="none" stroke="#ffe29a" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 1169" pathLength="1170"/>')
        add('</g>')
    label(641,195,'FJdeAssis',72,'url(#metal)',700,'middle')
    code(641,225,'TI  /  INFRAESTRUTURA','middle')
    for x,n,title,lines in [(302,'01  /  ANDROID','NAVUR Preview',['Assistente pessoal com foco','em organização e privacidade.']),(648,'02  /  GITHUB','Repositórios públicos',['Projetos, experimentos e','código aberto no GitHub.'])]:
        panel(x,310,332,135)
        code(x+20,339,n)
        label(x+20,377,title,24,white,700)
        for i,line in enumerate(lines):
            label(x+20,406+i*21,line,17,muted)
    panel(302,460,678,234)
    total=sum(d['count'] for d in days)
    label(323,498,f'{total} contribuições',24,white,700)
    code(958,497,'ÚLTIMOS 28 DIAS','end')
    peak=max([1]+[d['count'] for d in days])
    for i,d in enumerate(days):
        x=338+i*22.4
        n=d['count']
        h=round(102*n/peak) if n else 2
        top,left,right=('#ffe7a2','#dba344','#895a1f') if n else ('#393733','#2c2b29','#242422')
        add(f'<g transform="translate({x:.1f} 638)"><title>{d["date"]} · {n}</title><path fill="{left}" d="M-10 0l10 5v-{h}l-10 -5Z"/><path fill="{right}" d="M0 5l10 -5v-{h}l-10 5Z"/><path fill="{top}" d="M-10 -{h}l10 -5 10 5 -10 5Z"/></g>')
        if n and n < 100:
            label(x,625-h,n,14,gold,600,'middle')
        if i in (0,7,14,21,27):
            label(x,673,date.fromisoformat(d['date']).strftime('%d/%m'),14,muted,400,'middle')
    return '\n'.join(parts+['</svg>'])

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    data = json.loads((root / "data/contributions.json").read_text(encoding="utf-8"))
    (root / "contrib-heatmap.svg").write_text(render(data), encoding="utf-8")
