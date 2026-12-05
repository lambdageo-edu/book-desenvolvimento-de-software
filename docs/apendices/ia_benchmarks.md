# Apêndice: o que os benchmarks dizem sobre IA no desenvolvimento

Os capítulos trazem cuidados pontuais com código gerado por IA. Este apêndice responde a uma pergunta mais geral: **em quais atividades do desenvolvimento a IA já foi medida, e o que essas medidas permitem concluir?** Os números mudam a cada trimestre; o que dura é a forma de lê-los.

## 🧭 O padrão que se repete

Os resultados mais fortes aparecem onde **o ambiente diz se deu certo**: compilar, rodar os testes, subir o serviço, consultar uma métrica. Os mais fracos aparecem onde o resultado depende de contexto, de pessoas e de julgamento: entender o que o usuário quer, decidir a arquitetura, priorizar, coordenar.

| Atividade | Capítulo | Exemplos de avaliação | O que se observa |
|---|---|---|---|
| Elicitar requisitos | 3 | [ReqElicitGym](https://arxiv.org/html/2602.18306) | Entrevistando um usuário **simulado**, os modelos testados recuperaram de 8% a 32% dos requisitos implícitos. |
| Projetar a arquitetura | 4 | [R2ABench](https://arxiv.org/pdf/2604.06683) | Cobertura de componentes de 67% a 85% e relações entre eles quase sempre erradas (F1 abaixo de 0,18). |
| Resolver tarefas reais | 5 | SWE-bench; SWE-Lancer | Parte das tarefas é resolvida, com variação grande conforme o tipo de tarefa e o modelo. |
| Migrar entre frameworks | 8 | [ScarfBench](https://arxiv.org/pdf/2605.06754) | Quase tudo compila, mas, no estudo original, de 204 tarefas só uma gerou um programa totalmente equivalente ao original. |
| Compilar, implantar, observar | 7 e 8 | CompileBench; AI Deploy Bench; o11y-bench | As maiores taxas de sucesso, justamente onde há verificação automática. |
| Segurança | 5 e 8 | SWE-Lancer; SWE Atlas | Resultados baixos em avaliações pontuais. |
| Planejar, gerir riscos, coordenar | 2 | quase nenhum benchmark | Falta medida; isso **não** prova que a IA não ajuda. |

## 🔎 Como ler um resultado

!!! warning "Antes de citar um número"
    1. **Qual é a métrica?** "Passou nos smoke tests" é diferente de "o programa migrado é equivalente". Compilar é diferente de funcionar.
    2. **Quantas tarefas e quantas execuções?** Uma tarefa com 100% de sucesso não é evidência de capacidade.
    3. **Quem simula o usuário?** Um interlocutor simulado não discute prioridade, não muda de ideia e não responde pelo produto.
    4. **Quem mede?** Um fabricante que mede o próprio produto, ou um benchmark mantido por um dos concorrentes avaliados, merece uma segunda fonte.
    5. **Que geração de modelo?** Resultados de gerações diferentes não se comparam.

O trabalho de Bean et al. (2025) discute justamente a **validade de construto** dos benchmarks de modelos de linguagem: se a tarefa medida representa a capacidade que se quer afirmar.

## ⏱️ Benchmark não é produtividade

Um experimento controlado da [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), com 16 desenvolvedores experientes e 246 tarefas em projetos que eles já conheciam, encontrou tarefas **19% mais lentas** com ferramentas de IA do início de 2025, embora os participantes acreditassem ter ficado mais rápidos. É um estudo com amostra pequena e de um momento específico, e não vale como regra geral, mas mostra que a **percepção** de velocidade e a **medida** podem divergir.

## 🧑‍💻 O que isso muda para quem desenvolve

* O trabalho se desloca de escrever cada passo para **especificar, conferir e responsabilizar-se**. Quanto melhor o ambiente verifica (testes, CI, análise estática), mais se pode delegar.
* O que a IA não resolve sozinha concentra-se em requisitos, decisões de projeto, segurança e coordenação, que são o centro dos Capítulos 3, 4 e 2.
* Brooks já distinguia, em 1986, a dificuldade **acidental** (expressar o sistema em código) da **essencial** (decidir o que construir). A IA atua sobretudo na primeira; a segunda continua sendo de quem tem a visão do produto (Capítulo 1).
* Se você não consegue dizer **como saberia que está errado**, não delegue.

## 📚 Para saber mais

* JIMENEZ, C. E. et al. *SWE-bench: can language models resolve real-world GitHub issues?* ICLR, 2024.
* MISERENDINO, S. et al. *SWE-Lancer: can frontier LLMs earn $1 million from real-world freelance software engineering?* ICML, 2025.
* YANG, J. et al. *SWE-agent: agent-computer interfaces enable automated software engineering.* NeurIPS, 2024.
* HOU, X. et al. *Large language models for software engineering: a systematic literature review.* ACM TOSEM, v. 33, n. 8, 2024.
* CEMRI, M. et al. *Why do multi-agent LLM systems fail?* NeurIPS, 2025.
* BEAN, A. M. et al. *Measuring what matters: construct validity in large language model benchmarks.* NeurIPS, 2025.
* BROOKS, F. P. *No silver bullet: essence and accident in software engineering.* IEEE Computer, 1987.
* BECKER, J. et al. *Measuring the impact of early-2025 AI on experienced open-source developer productivity.* METR, 2025.
