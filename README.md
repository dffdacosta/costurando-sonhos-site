# Site do Costurando Sonhos Brasil

Site estático (HTML, CSS e JS), publicado pelo GitHub Pages.

## Como está organizado

- `_fonte/`: onde se edita o site.
  - `paginas/`: o conteúdo de cada página.
  - `cabecalho.html` e `rodape.html`: iguais em todas as páginas.
  - `csb.css` e `csb.js`: visual e comportamento do site todo.
  - `banner-hnk.html` e `hnk-pagina-wp.html`: banner e página da campanha Heineken Green Your City.
  - `montar.py`: gera as páginas publicadas a partir dos arquivos acima.
- `midia/`: fotos, logos, fontes e PDFs (mesmas pastas ano/mês do WordPress).
- O resto (`index.html`, `sustentabilidade/`, `assets/` etc.) é gerado pelo `montar.py`. Não edite à mão.

## Para atualizar

1. Edite os arquivos em `_fonte/`.
2. Rode `python3 _fonte/montar.py` na pasta do repositório.
3. Envie as alterações (commit e push). O site atualiza em cerca de 1 minuto.
