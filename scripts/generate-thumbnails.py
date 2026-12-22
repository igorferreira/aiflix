"""Gera capas editoriais SVG, PNG e JPEG sem baixar imagens de terceiros."""
import json
import subprocess
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parents[1]
images = root / 'public/assets/images'
catalog = json.loads((root / 'public/data/catalog.json').read_text())
styles = {
    'introducao-ia': (['Introdução à', 'inteligência artificial'], 'FUNDAMENTOS', '#93c5fd', 'CONCEITOS / POSSIBILIDADES'),
    'regressao-linear': (['Regressão', 'linear'], 'MACHINE LEARNING', '#5eead4', 'DADOS / PREVISÕES'),
    'arvore-decisao': (['Árvore de', 'decisão'], 'MACHINE LEARNING', '#fcd34d', 'REGRAS / ESCOLHAS'),
    'harness': (['Harness'], 'ENGENHARIA DE IA', '#fb7185', 'CONTROLE / EXECUÇÃO'),
    'gerencia-contexto': (['Gerência de', 'contexto'], 'ENGENHARIA DE IA', '#c4b5fd', 'INFORMAÇÃO / CONTEXTO'),
    'memoria-ia': (['Memória'], 'ENGENHARIA DE IA', '#f9a8d4', 'RETENÇÃO / RECUPERAÇÃO'),
    'agentes-ia': (['Agentes'], 'ENGENHARIA DE IA', '#fdba74', 'FERRAMENTAS / DECISÕES'),
    'langchain': (['LangChain'], 'APLICAÇÕES DE IA', '#a3e635', 'MODELOS / INTEGRAÇÕES'),
    'langgraph': (['LangGraph'], 'APLICAÇÕES DE IA', '#2dd4bf', 'ESTADO / FLUXOS'),
    'langsmith': (['LangSmith'], 'APLICAÇÕES DE IA', '#a5b4fc', 'RASTROS / AVALIAÇÕES'),
    'forward-deployed-engineer': (['Forward Deployed', 'Engineer (FDE)'], 'IA EM PRODUÇÃO COM O CLIENTE', '#fbbf24', 'DESCOBERTA / ENTREGA / OPERAÇÃO'),
}
assert set(styles) == {c['id'] for c in catalog['courses']}, 'Defina a identidade de cada curso antes de gerar.'
for number, course in enumerate(catalog['courses'], 1):
    lines, category, accent, subtitle = styles[course['id']]
    title = ''.join(f'<tspan x="64" y="{275 + i * 80}">{escape(line)}</tspan>' for i, line in enumerate(lines))
    points = [(850, 190), (1050, 230), (810, 370), (1020, 440)]
    links = ''.join(f'<path d="M{x} {y} L{points[(i+1)%4][0]} {points[(i+1)%4][1]}"/>' for i, (x,y) in enumerate(points))
    nodes = ''.join(f'<rect x="{x-22}" y="{y-22}" width="44" height="44" rx="{6 if number%2 else 22}" fill="{accent}"/>' for x,y in points)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<title>{escape(course['title'])} — IAFLIX</title>
<rect width="1200" height="630" fill="#12151c"/>
<path d="M760 0H1200V630H950Z" fill="{accent}" opacity="0.07"/>
<path d="M64 137H1136M64 520H1136" stroke="#39414e"/>
<rect x="64" y="164" width="56" height="5" fill="{accent}"/>
<g font-family="DejaVu Sans, sans-serif">
<text x="64" y="91" font-size="36" font-weight="bold" fill="#ff657a">IAFLIX</text>
<text x="1136" y="87" text-anchor="end" font-size="20" fill="#b6bfcc">CURADORIA DE VÍDEOS · {number:02}</text>
<text x="64" y="208" font-size="18" letter-spacing="2" fill="{accent}">{escape(category)}</text>
<text font-size="{55 if number in [1,11] else 68}" font-weight="bold" fill="#f5f7fc">{title}</text>
<text x="64" y="461" font-size="19" fill="#b6bfcc">{escape(subtitle)}</text>
<text x="64" y="570" font-size="20" fill="#dbe1eb">CURSO GRATUITO</text>
<text x="1136" y="570" text-anchor="end" font-size="19" fill="#b6bfcc">APRENDA NO SEU RITMO</text>
</g>
<g stroke="{accent}" stroke-width="3" fill="none" opacity="0.55">{links}</g>{nodes}
</svg>'''
    source = images / f"course-{course['id']}.svg"
    source.write_text(svg)
    png = source.with_suffix('.png')
    subprocess.run(['magick', '-background', '#12151c', str(source), '-strip', 'PNG24:' + str(png)], check=True)
    social = images / 'social' / f"course-{course['id']}-v2.jpg"
    subprocess.run(['magick', str(png), '-strip', '-quality', '90', str(social)], check=True)
    assert social.stat().st_size < 600000
print(f'{len(catalog["courses"])} capas SVG/PNG e thumbnails sociais JPEG gerados em 1200×630.')
