"""
Checagem estrutural do projeto $INCRO (sem dependências externas).

Confere as regras da atividade que dá para verificar só lendo os arquivos:
  - todo arquivo que o index.html referencia existe;
  - HTML e CSS separados (sem <style> nem style="..." no HTML);
  - sem JavaScript (<script>);
  - Tailwind ligado e com as classes que o HTML usa.

Como rodar (na pasta do projeto):
    python tests/check_estrutura.py
"""
from html.parser import HTMLParser
from pathlib import Path
import sys

RAIZ = Path(__file__).resolve().parent.parent
HTML = RAIZ / "index.html"
TAILWIND = RAIZ / "css" / "tailwind.css"
ESTILO = RAIZ / "css" / "style.css"

# Classes que não são do Tailwind (vêm do style.css) ou são só marcadores
CLASSES_PROPRIAS = {
    "logo", "cartao", "cartao-escuro", "item-menu", "item-ativo", "icone",
    "menu-rolagem", "botao-primario", "botao-secundario", "link-menta",
    "selo", "selo-sucesso", "selo-neutro", "selo-alerta", "grafico", "coluna",
    "barra", "barra-confirmada", "rotulo-barra", "data-barra", "legenda",
    "tabela", "valor",
}


class LeitorHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []          # arquivos locais referenciados
        self.classes = set()
        self.tags = []
        self.inline_style = []
        self.stylesheets = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if "style" in a:
            self.inline_style.append(tag)
        if "class" in a:
            self.classes.update(a["class"].split())
        for chave in ("href", "src"):
            valor = a.get(chave)
            if valor and not valor.startswith(("#", "http", "mailto:")):
                self.refs.append(valor)
        if tag == "link" and a.get("rel") == "stylesheet":
            self.stylesheets.append(a.get("href"))


def escapar_classe(nome):
    """Converte 'lg:flex' em '.lg\\:flex', como aparece no CSS compilado."""
    especiais = ":[]%./#()"
    return "." + "".join("\\" + c if c in especiais else c for c in nome)


def main():
    erros = []
    leitor = LeitorHTML()
    leitor.feed(HTML.read_text(encoding="utf-8"))

    # 1. Arquivos referenciados existem
    for ref in leitor.refs:
        if not (RAIZ / ref).exists():
            erros.append(f"Arquivo referenciado não existe: {ref}")

    # 2. HTML separado do CSS
    if "style" in leitor.tags:
        erros.append("Há uma tag <style> no HTML (o CSS deve ficar em arquivo .css)")
    if leitor.inline_style:
        erros.append(f"Há style=\"...\" inline em: {', '.join(leitor.inline_style)}")
    for css in (TAILWIND, ESTILO):
        if not css.exists():
            erros.append(f"Arquivo CSS ausente: {css.relative_to(RAIZ)}")

    # 3. Sem JavaScript
    if "script" in leitor.tags:
        erros.append("Há <script> no HTML (a atividade não usa JavaScript)")

    # 4. Tailwind ligado e com as classes usadas
    if "css/tailwind.css" not in leitor.stylesheets:
        erros.append("O index.html não carrega css/tailwind.css")
    elif TAILWIND.exists():
        css = TAILWIND.read_text(encoding="utf-8")
        faltando = sorted(
            c for c in leitor.classes - CLASSES_PROPRIAS
            if escapar_classe(c) not in css
        )
        if faltando:
            erros.append("Classes do Tailwind sem estilo compilado: " + ", ".join(faltando))

    total = 4
    if erros:
        print(f"FALHOU ({len(erros)} problema(s)):")
        for e in erros:
            print("  ✗", e)
        sys.exit(1)
    print(f"OK: {total} checagens passaram "
          f"({len(leitor.refs)} arquivos referenciados, "
          f"{len(leitor.classes - CLASSES_PROPRIAS)} classes Tailwind).")


if __name__ == "__main__":
    main()
