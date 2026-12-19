"""Gera as imagens SVG dos diagramas do livro a partir do código Mermaid.

Cada diagrama aparece no Markdown como uma imagem seguida do seu código:

    ![texto alternativo](diagramas/nome.svg){ .diagrama }

    ??? note "Código Mermaid do diagrama"
        ```text
        flowchart LR
            ...
        ```

O código é a fonte; a imagem é gerada. Depois de mudar um diagrama, rode:

    python scripts/gerar_diagramas.py

Requer o Node.js e o Mermaid CLI (`npm install -g @mermaid-js/mermaid-cli`), ou
a variável MMDC com o caminho do executável `mmdc`.

Os diagramas na notação da UML usam o PlantUML, com o código numa caixa
"Código PlantUML do diagrama". Para gerá-los, defina PLANTUML_JAR com o caminho
do plantuml.jar (requer Java); sem ela, esses diagramas ficam como estão.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DOCS = RAIZ / "docs"

PADRAO = re.compile(
    r"!\[[^\]]*\]\((?P<svg>[^)\s]+\.svg)\)\{ \.diagrama \}\n\n"
    r'\?\?\? note "Código Mermaid do diagrama"\n'
    r"    ```text\n(?P<codigo>.*?)\n    ```",
    re.S,
)

PADRAO_PLANTUML = re.compile(
    r"!\[[^\]]*\]\((?P<svg>[^)\s]+\.svg)\)\{ \.diagrama \}\n\n"
    r'\?\?\? note "Código PlantUML do diagrama"\n'
    r"    ```text\n(?P<codigo>.*?)\n    ```",
    re.S,
)

ESTILO_PLANTUML = RAIZ / "scripts" / "estilo-plantuml.cfg"

CONFIG = {
    "theme": "default",
    "fontFamily": "Inter, Arial, sans-serif",
    "htmlLabels": False,
    "flowchart": {"htmlLabels": False},
    "class": {"htmlLabels": False},
}


def mmdc() -> list[str]:
    if os.environ.get("MMDC"):
        return [os.environ["MMDC"]]
    if shutil.which("mmdc"):
        return ["mmdc"]
    sys.exit("Mermaid CLI não encontrado: instale @mermaid-js/mermaid-cli ou defina MMDC.")


def tamanho_fixo(svg: Path) -> None:
    """Troca a largura de 100% pela largura real, para a imagem não esticar."""
    texto = svg.read_text(encoding="utf-8")
    caixa = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', texto)
    if not caixa:
        return
    largura, altura = (round(float(v)) for v in caixa.groups())
    texto = re.sub(r'<svg id="my-svg" width="100%"', f'<svg id="my-svg" width="{largura}" height="{altura}"', texto, count=1)
    texto = re.sub(r'style="max-width: [\d.]+px;', 'style="', texto, count=1)
    # Algumas formas viram caminhos com milhares de pontos: uma casa decimal basta.
    texto = re.sub(r"(\d+\.\d)\d+", r"\1", texto)
    svg.write_text(texto, encoding="utf-8")


def main() -> None:
    comando = mmdc()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        config = tmp / "config.json"
        config.write_text(json.dumps(CONFIG), encoding="utf-8")
        navegador = tmp / "puppeteer.json"
        navegador.write_text(json.dumps({"args": ["--no-sandbox"]}), encoding="utf-8")
        total = 0
        for md in sorted(DOCS.rglob("*.md")):
            for achado in PADRAO.finditer(md.read_text(encoding="utf-8")):
                destino = (md.parent / achado["svg"]).resolve()
                destino.parent.mkdir(parents=True, exist_ok=True)
                fonte = tmp / (destino.stem + ".mmd")
                fonte.write_text(textwrap.dedent(achado["codigo"]) + "\n", encoding="utf-8")
                subprocess.run(
                    [*comando, "-q", "-i", str(fonte), "-o", str(destino), "-b", "white",
                     "-c", str(config), "-p", str(navegador)],
                    check=True,
                )
                tamanho_fixo(destino)
                total += 1
                print(destino.relative_to(RAIZ))
        jar = os.environ.get("PLANTUML_JAR")
        for md in sorted(DOCS.rglob("*.md")):
            for achado in PADRAO_PLANTUML.finditer(md.read_text(encoding="utf-8")):
                destino = (md.parent / achado["svg"]).resolve()
                if not jar:
                    print(f"{destino.relative_to(RAIZ)}: defina PLANTUML_JAR para gerar")
                    continue
                svg = subprocess.run(
                    ["java", "-jar", jar, "-tsvg", "-pipe", "-charset", "UTF-8",
                     "-config", str(ESTILO_PLANTUML)],
                    input=textwrap.dedent(achado["codigo"]) + "\n",
                    capture_output=True, text=True, check=True,
                ).stdout
                destino.write_text(svg, encoding="utf-8")
                total += 1
                print(destino.relative_to(RAIZ))
        print(f"{total} diagramas gerados.")


if __name__ == "__main__":
    main()
