# Desenvolvimento de Software

Livro aberto sobre como construir, entregar e manter software, da Coleção LambdaGeo.

**Leia online:** [lambdageo-edu.github.io/book-desenvolvimento-de-software](https://lambdageo-edu.github.io/book-desenvolvimento-de-software/)

> **Livro em construção e em revisão.** Está sendo construído com inteligência artificial, a partir de
> alguns materiais do autor, e está em processo de revisão pelo autor. Pode conter erros, imprecisões
> ou informações desatualizadas: confira o que for importante nas fontes citadas.

## Conteúdo

| Parte | Capítulos |
|---|---|
| I. Fundamentos | 1. Introdução ao desenvolvimento de software; 2. Processos: do cascata ao ágil e DevOps |
| II. Requisitos e projeto | 3. Especificação de requisitos; 4. Projeto e arquitetura de software |
| III. Construção | 5. Implementação e qualidade de código; 6. Testes e validação |
| IV. Entrega e evolução | 7. Integração e entrega contínua (CI/CD); 8. Evolução, manutenção e débito técnico |
| Apêndices | Roteiro pronto para produção (segurança e LGPD); HTTP e APIs; Git e contêineres; o que os benchmarks dizem sobre IA |

Os exemplos usam Python (pytest, FastAPI) e GitHub Actions. O projeto de exemplo é o
[TaskFlow](https://github.com/lambdageo-edu/taskflow).

## Como gerar o livro localmente

O livro é escrito em Markdown, em `docs/`, e publicado com o [Zensical](https://zensical.org/), que lê o `mkdocs.yml`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

zensical serve              # pré-visualização em http://localhost:8000
zensical build --strict     # build completo; avisos interrompem o processo
```

Os diagramas são imagens SVG em `docs/capitulos/diagramas/`, geradas do código Mermaid que
aparece logo abaixo de cada uma. Depois de mudar um diagrama, refaça as imagens (requer Node.js e
`npm install -g @mermaid-js/mermaid-cli`):

```bash
python scripts/gerar_diagramas.py
```

A figura de casos de uso em notação UML vem do PlantUML: para refazê-la, defina `PLANTUML_JAR` com o
caminho do `plantuml.jar` (requer Java).

A publicação acontece pelo GitHub Actions a cada mudança na branch `main`. Em pull requests, o
workflow só faz o build em modo estrito e confere os links.

## Como contribuir

Correções e sugestões são bem-vindas por [issues](https://github.com/lambdageo-edu/book-desenvolvimento-de-software/issues)
e pull requests. Antes de enviar, rode `zensical build --strict`. Ao propor uma fonte nova,
informe autor, título, ano e, quando houver, o endereço.

## Licença

O texto do livro segue a [CC BY-NC-SA 4.0](LICENSE). O código dos exemplos segue a licença
MIT ([LICENSE-CODIGO](LICENSE-CODIGO)).

Copyright (c) Sergio Souza Costa.
