import re
"""Gera as pastas de entrega a partir de _fonte/.
- para-colar-no-wordpress/: 1 arquivo por página, pronto para colar num widget HTML do Elementor.
- previa-local/: as mesmas páginas como sites completos, com links entre os arquivos (só para olhar no computador).
"""
import pathlib, re
raiz=pathlib.Path(__file__).parent
f=raiz/'_fonte'
css=(f/'csb.css').read_text(); js=(f/'csb.js').read_text()
cab=(f/'cabecalho.html').read_text(); rod=(f/'rodape.html').read_text()
paginas={ # arquivo de origem: (nome da página no WordPress, título)
 'home':('Página Inicial','Costurando Sonhos Brasil | Moda consciente e empoderamento social'),
 'sustentabilidade':('Sustentabilidade','Sustentabilidade | Costurando Sonhos Brasil'),
 'como-ajudar':('Como Ajudar','Como ajudar | Costurando Sonhos Brasil'),
 'instituto':('Instituto Costurando Sonhos Brasil','Instituto Costurando Sonhos Brasil'),
 'transparencia':('Transparência','Transparência | Costurando Sonhos Brasil'),
 'produtos-personalizados':('Produtos Personalizados','Brindes corporativos e produtos personalizados | Costurando Sonhos Brasil'),
}
colar=raiz/'para-colar-no-wordpress'; colar.mkdir(exist_ok=True)
previa=raiz/'previa-local'; previa.mkdir(exist_ok=True)
locais={'':'home.html','sustentabilidade':'sustentabilidade.html','como-ajudar':'como-ajudar.html',
        'instituto-costurando-sonhos-brasil':'instituto.html','transparencia':'transparencia.html','produtos-personalizados':'produtos-personalizados.html'}
def troca(m):
    slug,anc=m.group(1),m.group(2) or ''
    if slug in locais: return f'href="{locais[slug]}{anc}"'
    return f'href="https://costurandosonhosbrasil.com.br/{slug}/{anc}"'
for nome,(wp,tit) in paginas.items():
    corpo=(f/'paginas'/f'{nome}.html').read_text().replace('@@BANNER_HNK@@',(f/'banner-hnk.html').read_text()).replace('@@BANNER_HNK_COMENTADO@@',re.sub(r'<!--(.*?)-->',r'[\1]',(f/'banner-hnk.html').read_text(),flags=re.S))
    bloco=f'''<!-- ============================================================
 PÁGINA "{wp}" | cole TUDO num único widget HTML do Elementor.
 Página com layout "Elementor Canvas"; container em largura total e sem padding.
============================================================ -->
<style>
{css}
</style>
{cab}
{corpo}
{rod}
<script>
{js}
</script>
'''
    (colar/f'{nome}.html').write_text(bloco)
    html=f'<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{tit}</title>\n</head>\n<body style="margin:0">\n{bloco}</body>\n</html>\n'
    html=re.sub(r'href="/([a-z0-9-]*)/?(#[a-z0-9-]+)?"',troca,html)
    (previa/f'{nome}.html').write_text(html)
    print('ok',nome)
