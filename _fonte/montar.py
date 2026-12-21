"""Gera o site estático a partir de _fonte/.

Uso (na pasta do repositório):  python3 _fonte/montar.py

- Cada página vira <slug>/index.html (a home vira index.html), mantendo os
  mesmos endereços do site antigo em WordPress.
- CSS e JS compartilhados ficam em assets/.
- Fotos e PDFs ficam em midia/ (mesmas pastas ano/mês do WordPress).
"""
import json, pathlib, re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
F = RAIZ / '_fonte'
DOMINIO = 'https://costurandosonhosbrasil.com.br'
# Enquanto o site estiver só no endereço de teste do GitHub (dffdacosta.github.io/costurando-sonhos-site/),
# os links precisam começar com /costurando-sonhos-site. Quando o domínio apontar para o GitHub, troque para ''.
BASE = ''

mapa = json.loads((F / 'mapa-midia.json').read_text())  # caminho no WordPress -> arquivo em midia/


def midia(m):
    caminho = m.group(1)
    if caminho in mapa:
        return '/' + mapa[caminho]
    raise SystemExit(f'Arquivo de mídia não encontrado em midia/: {caminho}')


def ajusta_links(html):
    html = html.replace('&#038;', '&')
    # i0.wp.com (CDN do WordPress) e links diretos para wp-content/uploads -> /midia/
    html = re.sub(r'https://i0\.wp\.com/costurandosonhosbrasil\.com\.br/wp-content/uploads/([^"\'?\s)]+)(\?[^"\'\s)]*)?', midia, html)
    html = re.sub(r'https://costurandosonhosbrasil\.com\.br/wp-content/uploads/([^"\'?\s)]+)', midia, html)
    # links absolutos para o próprio site viram relativos
    html = html.replace('href="https://costurandosonhosbrasil.com.br/', 'href="/')
    html = re.sub(r'\s(data-recalc-dims|data-skip-lazy)="[^"]*"', '', html)
    return html


css = (F / 'csb.css').read_text()
fontes = re.match(r'@import url\("([^"]+)"\);\n', css)
css = css[fontes.end():]
URL_FONTES = fontes.group(1)
js = (F / 'csb.js').read_text()
cab = (F / 'cabecalho.html').read_text()
rod = (F / 'rodape.html').read_text()

# arquivo de origem: (endereço, título, descrição)
PAGINAS = {
    'home': ('', 'Costurando Sonhos Brasil | Moda consciente e empoderamento social',
             'Desde 2017 em Paraisópolis, unimos moda consciente e empoderamento social: cursos de corte e costura que geram renda e autonomia para mulheres.'),
    'quemsomos': ('quemsomos', 'Quem somos | Costurando Sonhos Brasil',
                  'Conheça a história do Costurando Sonhos Brasil, nossa missão, visão, valores e as comunidades onde atuamos.'),
    'sustentabilidade': ('sustentabilidade', 'Sustentabilidade | Costurando Sonhos Brasil',
                         'Upcycling, reaproveitamento de materiais e economia circular: como transformamos resíduos em novas oportunidades.'),
    'produtos-personalizados': ('produtos-personalizados', 'Brindes corporativos e produtos personalizados | Costurando Sonhos Brasil',
                                'Brindes corporativos, kits de onboarding, uniformes e EPIs com materiais sustentáveis e impacto social em cada peça.'),
    'como-ajudar': ('como-ajudar', 'Como ajudar | Costurando Sonhos Brasil',
                    'Doe pelo Mercado Pago ou PIX, doe materiais, seja voluntária ou contrate nossos produtos.'),
    'instituto': ('instituto-costurando-sonhos-brasil', 'Instituto Costurando Sonhos Brasil',
                  'Capacitação profissional, geração de renda e empreendedorismo para mulheres, meninas e pessoas LGBTQIAP+ em comunidades do Brasil.'),
    'transparencia': ('transparencia', 'Transparência | Costurando Sonhos Brasil',
                      'Relatórios sociais anuais, CNPJ, estatuto, atas e certificados do Instituto Costurando Sonhos Brasil.'),
    'politica-de-trocas-e-devolucoes': ('politica-de-trocas-e-devolucoes', 'Política de trocas e devoluções | Costurando Sonhos Brasil', 'Como funcionam trocas e devoluções na Costurando Sonhos Brasil.'),
    'codigo-de-conduta-para-fornecedores': ('codigo-de-conduta-para-fornecedores', 'Código de conduta para fornecedores | Costurando Sonhos Brasil', 'Compromissos sociais e ambientais que pedimos aos nossos fornecedores.'),
    'politica-de-privacidade': ('politica-de-privacidade', 'Política de privacidade | Costurando Sonhos Brasil', 'Como tratamos e protegemos os seus dados pessoais, de acordo com a LGPD.'),
    '404': ('404', 'Página não encontrada | Costurando Sonhos Brasil', 'Página não encontrada.'),
}
NAO_INDEXAR = {'404'}


def com_base(html):
    return re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}/', html)


def documento(titulo, descricao, endereco, corpo, indexar=True, extra_head=''):
    url = DOMINIO + '/' + (endereco + '/' if endereco else '')
    robots = '' if indexar else '<meta name="robots" content="noindex">\n'
    return com_base(f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Costurando Sonhos Brasil">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}/midia/2025/01/quem-somos-costurando-sonhos-brasil.jpg">
<meta property="og:locale" content="pt_BR">
<link rel="icon" type="image/png" href="/midia/favicon.png">
<link rel="apple-touch-icon" href="/midia/apple-touch-icon.png">
<meta name="theme-color" content="#7B2A8C">
{extra_head}</head>
<body>
{corpo}
</body>
</html>
''')


HEAD_CSB = f'''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{URL_FONTES}">
<link rel="stylesheet" href="/assets/csb.css">
<script src="/assets/csb.js" defer></script>
'''

(RAIZ / 'assets').mkdir(exist_ok=True)
(RAIZ / 'assets' / 'csb.css').write_text('body{margin:0}\n' + css)
(RAIZ / 'assets' / 'csb.js').write_text(js)

for nome, (endereco, titulo, descricao) in PAGINAS.items():
    corpo = (F / 'paginas' / f'{nome}.html').read_text()
    extra = HEAD_CSB
    if nome == '404':
        # Links antigos do WordPress (/wp-content/uploads/...) levam para o mesmo arquivo em /midia/
        redirecionar = {'/wp-content/uploads/' + k: '/' + v for k, v in mapa.items()}
        # versões antigas dos relatórios, substituídas no WordPress
        for antigo, novo in {'2025/07/RELATORIO-SOCIAL-ICSB-2022.pdf': '2025/12/RELATORIO-SOCIAL-ICSB-2022-1.pdf',
                             '2025/07/RELATORIO-SOCIAL-ICSB-2022-1.pdf': '2025/12/RELATORIO-SOCIAL-ICSB-2022-1.pdf',
                             '2025/07/RELATORIO-SOCIAL-ICSB-2023.pdf': '2025/12/RELATORIO-SOCIAL-ICSB-2023-1.pdf',
                             '2025/07/RELATORIO-SOCIAL-ICSB-2024.pdf': '2025/12/RELATORIO-SOCIAL-ICSB-2024-2.pdf'}.items():
            redirecionar['/wp-content/uploads/' + antigo] = '/' + mapa[novo]
        extra = ('<script>(function(){var m=' + json.dumps(redirecionar) + ';var d=m[location.pathname];'
                 'if(d)location.replace(d);})();</script>\n') + extra
    html = documento(titulo, descricao, endereco, ajusta_links(cab + '\n' + corpo + '\n' + rod),
                     indexar=nome not in NAO_INDEXAR, extra_head=extra)
    if nome == '404':
        destino = RAIZ / '404.html'
    elif endereco:
        destino = RAIZ / endereco / 'index.html'
    else:
        destino = RAIZ / 'index.html'
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(html)
    print('ok', destino.relative_to(RAIZ))

# sitemap
urls = [DOMINIO + '/' + (e + '/' if e else '') for n, (e, _, _) in PAGINAS.items() if n not in NAO_INDEXAR]
(RAIZ / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
(RAIZ / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n')
(RAIZ / '.nojekyll').write_text('')
(RAIZ / 'CNAME').write_text('costurandosonhosbrasil.com.br\n')
print('ok sitemap.xml, robots.txt')
