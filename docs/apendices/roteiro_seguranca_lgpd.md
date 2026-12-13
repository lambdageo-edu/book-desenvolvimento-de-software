# Apêndice: roteiro pronto para produção (segurança e LGPD)

Os capítulos explicam cada prática de segurança no momento em que ela aparece no ciclo de vida ([Capítulo 2](../capitulos/02_processos_desenvolvimento.md#ciclo-de-vida-e-devsecops)). Este apêndice junta tudo numa lista de conferência para usar num projeto real: cada entrega passa pelo checklist, e o sistema só vai ao ar publicamente depois de passar pela [porta de saída](#porta-de-saida). Cada item diz, em uma linha, por que importa, e aponta para a seção do livro que o explica.

## 🧭 Como usar

* **Quem marca:** a equipe do projeto, a cada entrega, com um link de evidência por item (*commit*, *issue*, print ou documento).
* **Quem confere:** quem orienta ou revisa o projeto. Item não marcado vira tarefa da entrega seguinte.
* **Onde guardar:** copie este roteiro para o repositório (por exemplo, `docs/seguranca-lgpd.md`) e o inventário de dados para `docs/inventario-dados.md`, e atualize-os no mesmo *pull request* que muda o comportamento ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#documentacao-de-software)).
* **Régua técnica:** o OWASP Top 10:2025 para os riscos ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#codigo-seguro)) e o nível 1 do OWASP ASVS para a revisão ([Capítulo 3](../capitulos/03_especificacao_requisitos.md#requisitos-de-seguranca)). Os códigos A01 a A10 nos itens apontam para o Top 10.
* **Régua legal:** a LGPD pede segurança "desde a concepção do produto ou serviço até a sua execução" (art. 46, § 2º). Por isso o checklist começa antes do código.

## ✅ Checklist por etapa

São seis etapas. A maior parte do trabalho fica nas duas primeiras, onde mudar é barato.

### 1. Concepção e requisitos

- [ ] **Inventário de dados pessoais preenchido** ([modelo](#modelo-de-inventario-de-dados-pessoais)). Sem saber o que o sistema coleta, não dá para proteger nem justificar.
- [ ] **Cada dado tem uma finalidade escrita e é necessário a ela.** Dado que não se coleta não vaza ([Capítulo 3](../capitulos/03_especificacao_requisitos.md#requisitos-de-seguranca)).
- [ ] **Base legal escolhida para cada finalidade** ([LGPD em uma página](#lgpd-em-uma-pagina)). Num órgão público, o consentimento é exceção.
- [ ] **Verificado se há dados sensíveis, de crianças, adolescentes ou idosos, ou em larga escala.** Esses casos elevam o risco e costumam pedir RIPD.
- [ ] **Decidido se o projeto precisa de RIPD** ([critérios](#quando-fazer-um-ripd)). Feito no começo, evita redesenhar o sistema no fim.
- [ ] **Definido se o projeto é institucional ou pessoal.** Isso decide quem é o controlador, quem responde como encarregado e onde o sistema pode ficar. Projeto pessoal que vira institucional refaz este passo.
- [ ] **Unidade responsável e local de hospedagem definidos.** Num projeto institucional, a instituição é a controladora, e a hospedagem precisa ser combinada com a área de TI cedo.
- [ ] **Se a pesquisa envolve pessoas, verificado se precisa de aprovação de um comitê de ética.** O parecer pode limitar o que o sistema coleta ([Capítulo 6](../capitulos/06_testes_validacao.md#analisar)).
- [ ] **Requisitos de segurança escritos como *issues*, de forma verificável, incluindo histórias de abuso.** Requisito fora do *backlog* não é implementado ([Capítulo 3](../capitulos/03_especificacao_requisitos.md#historias-de-abuso)).
- [ ] **Decidido quem pode criar uma conta.** Com cadastro aberto, "só usuários autenticados" quer dizer "qualquer pessoa" ([Capítulo 3](../capitulos/03_especificacao_requisitos.md#quem-pode-criar-uma-conta)).

### 2. Design

- [ ] **Perfis e permissões desenhados, negando acesso por padrão.** Controle de acesso quebrado é o risco A01 ([Capítulo 4](../capitulos/04_projeto_arquitetura.md#seguranca-desde-o-projeto)).
- [ ] **Modelagem de ameaças feita e guardada no repositório**, com o que ficou em aberto. Falha de projeto não se corrige com código (A06) ([Capítulo 4](../capitulos/04_projeto_arquitetura.md#modelagem-de-ameacas)).
- [ ] **Privacidade por padrão:** conteúdo novo nasce privado, campos opcionais desligados, dados pseudonimizados ou anonimizados no que vai para análise ou publicação ([Capítulo 3](../capitulos/03_especificacao_requisitos.md#privacidade-por-padrao)).
- [ ] **Autenticação de uma biblioteca madura, do *framework* ou de um provedor de identidade (como o login institucional).** O TaskFlow escreve a sua para ensinar; num sistema real, login caseiro é fonte frequente de falha (A07) ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#senhas-e-sessoes)).
- [ ] **Idade mínima definida e checada no cadastro.** Se o sistema não é para menores, o cadastro pede a confirmação de idade. Se é, dados de crianças pedem consentimento específico de um dos pais (art. 14).
- [ ] **Prazo de retenção de cada dado definido** (quando apagar ou anonimizar). A LGPD prevê o fim do tratamento quando a finalidade se cumpre (arts. 15 e 16).
- [ ] **Plano de *logs*:** quem fez o quê e quando, sem dados pessoais em texto aberto (A09) ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#registrar-e-monitorar-para-a-seguranca)).
- [ ] **Plataformas externas** (coleta de campo, formulários, nuvem): conferido onde guardam os dados e se o projeto está privado. A plataforma também trata os dados e entra no inventário.
- [ ] **Exportar e apagar os dados de uma pessoa é possível.** Sem isso o sistema não atende os direitos do titular (art. 18).

### 3. Desenvolvimento

- [ ] **Segredos fora do código**: `.env` no `.gitignore` e no `.dockerignore`, nenhuma senha, *token* ou chave no repositório ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#segredos-fora-do-codigo)). Se vazar, siga o [apêndice de Git](git_conteineres.md#commitei-um-segredo-e-agora).
- [ ] **Varredura de segredos ativa** (Gitleaks ou o *secret scanning* do GitHub), no histórico inteiro ([Capítulo 7](../capitulos/07_integracao_entrega_continua.md#seguranca-no-pipeline)).
- [ ] **Dependências fixadas e monitoradas** (Dependabot, `pip-audit`, `npm audit`). A cadeia de suprimentos é o risco A03 ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#dependencias-e-vulnerabilidades)).
- [ ] **Banco acessado só por ORM ou consultas parametrizadas** (A05) ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#separar-comando-de-dado)).
- [ ] **Toda entrada validada no servidor.** O cliente pode ser contornado ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#validar-a-entrada-na-fronteira)).
- [ ] **Autorização conferida no servidor em cada rota e em cada objeto.** Esconder um botão não impede a chamada direta à API (A01) ([Capítulo 4](../capitulos/04_projeto_arquitetura.md#modelagem-de-ameacas)).
- [ ] **Senhas com um *hash* próprio para senhas** (Argon2id ou o do *framework*), nunca reversível (A04) ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#senhas-e-sessoes)).
- [ ] **Limite de tentativas de *login* e de requisições** ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#limite-de-tentativas)).
- [ ] **Erros tratados sem mostrar detalhes ao usuário, com o modo de depuração desligado em produção** (A10, A02) ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#tratamento-de-erros)).
- [ ] **Painéis de dados com acesso protegido e sem planilhas com dados pessoais na pasta do sistema.** Painel aberto mostra os dados a qualquer um com o link.
- [ ] ***Logs* sem CPF, e-mail, senha, *token* ou conteúdo de formulário** ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#registrar-e-monitorar-para-a-seguranca)).
- [ ] **Nenhum dado pessoal real ou segredo colado em ferramentas de IA; código gerado revisado como qualquer outro** ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#o-que-nao-entregar-a-ferramenta)).

### 4. Testes e revisão

- [ ] **Teste automatizado de autorização:** a pessoa A não lê nem altera dados da pessoa B, nem por outro caminho ([Capítulo 6](../capitulos/06_testes_validacao.md#testes-com-banco-e-permissoes-o-taskflow)).
- [ ] **Cada história de abuso virou teste** ([Capítulo 6](../capitulos/06_testes_validacao.md#da-historia-de-abuso-ao-teste)).
- [ ] **Análise estática e de dependências rodando no *pipeline*** (Bandit, `pip-audit`, Trivy) ([Capítulo 7](../capitulos/07_integracao_entrega_continua.md#seguranca-no-pipeline)).
- [ ] **Revisão de segurança no *pull request*, usando o ASVS nível 1 como lista** ([Capítulo 5](../capitulos/05_implementacao_qualidade.md#revisao-de-codigo-code-review)).
- [ ] **Varredura dinâmica (ZAP) num ambiente de teste, nunca em produção** ([Capítulo 7](../capitulos/07_integracao_entrega_continua.md#testar-a-aplicacao-em-execucao-dast-e-teste-de-invasao)).
- [ ] **Dados de teste fictícios**, nunca cópia da base real. A exceção é ensaiar uma migração, num ambiente com a mesma proteção da produção, apagando a cópia depois ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#migracoes-de-dados)).
- [ ] **Verificação de implantação do *framework*, se houver** (no Django, `python manage.py check --deploy` sem alertas).

### 5. Deploy

- [ ] **Hospedagem combinada por escrito**, incluindo quem administra o servidor, o domínio e o *backup* ([o que combinar](#o-que-combinar-com-a-area-de-ti)).
- [ ] **HTTPS com certificado válido, HTTP redirecionando e HSTS ligado** (A04) ([Capítulo 7](../capitulos/07_integracao_entrega_continua.md#do-conteiner-ao-servidor)).
- [ ] **Só as portas necessárias abertas; banco e painel de administração fora da internet aberta** (VPN, Tailscale ou restrição de IP) (A02).
- [ ] **A proteção está ligada na configuração que de fato é implantada:** pedidos além do limite são recusados, a porta da API não responde de fora ([Capítulo 7](../capitulos/07_integracao_entrega_continua.md#a-protecao-esta-ligada)).
- [ ] **Cadastro fechado enquanto o sistema roda em rede restrita**, com contas criadas à mão até a porta de saída.
- [ ] **Senhas padrão trocadas e usuário do banco com privilégio mínimo.**
- [ ] **Contêiner ou servidor atualizado, com a aplicação rodando sem *root*** ([Capítulo 7](../capitulos/07_integracao_entrega_continua.md#empacotando-em-um-conteiner-dockerfile)).
- [ ] **Segredos de produção diferentes dos de desenvolvimento**, inclusive chave da aplicação, *tokens* de API e chaves de notificação (como as VAPID).
- [ ] **Aviso de privacidade no sistema:** quais dados, para quê, base legal, retenção e contato do encarregado (arts. 6º e 9º).
- [ ] **Cópia de segurança configurada e uma restauração testada antes de abrir** ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#copias-de-seguranca-e-restauracao)).

### 6. Operação

- [ ] **Responsável pela manutenção nomeado para depois que a equipe sair.** Sistema sem dono para de receber atualização.
- [ ] **Atualizações de segurança com rotina fixa e alertas tratados** ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#quando-uma-vulnerabilidade-aparece)).
- [ ] **Canal para relatar falhas** (`SECURITY.md`) ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#documentacao-de-software)).
- [ ] **Monitoramento de disponibilidade, erros e falhas de *login*, com alguém avisado** ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#registrar-e-monitorar-para-a-seguranca)).
- [ ] **Plano de incidente de uma página**, com os contatos de quem decide, da equipe de resposta a incidentes da instituição e do encarregado ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#resposta-a-incidentes)).
- [ ] **Pedidos de titulares (acesso, correção, exclusão) encaminhados ao encarregado e atendidos no sistema** (art. 18).
- [ ] **Revisão anual:** inventário atualizado, acessos de quem saiu removidos, dados vencidos apagados.
- [ ] **Encerramento planejado:** ao fim do projeto, dados apagados ou anonimizados e servidor desligado ([Capítulo 8](../capitulos/08_evolucao_manutencao.md#remover-funcionalidades)).

## 🚪 Porta de saída

Se qualquer resposta for não, o sistema não vai ao ar publicamente. Ele pode rodar numa rede restrita (Tailscale ou VPN) e com dados fictícios até tudo virar sim.

1. O inventário de dados está preenchido e revisado, e nenhum dado está sem finalidade.
2. A base legal está registrada, e o RIPD foi feito se os critérios pedem.
3. O controlador está definido. Se for a instituição, a hospedagem foi acordada com a área de TI e a unidade responsável está ciente.
4. A varredura de segredos está limpa e o modo de depuração está desligado.
5. O HTTPS está ativo, e o banco e o painel de administração não estão abertos à internet.
6. O teste de autorização passa: uma pessoa não vê nem altera dados de outra.
7. Não há dependência com vulnerabilidade alta ou crítica conhecida.
8. A cópia de segurança existe e uma restauração foi testada.
9. O aviso de privacidade está no ar com o contato do encarregado.
10. Há um responsável pela operação e um plano de incidente com os contatos certos.

## 📋 Modelo de inventário de dados pessoais

Uma linha por dado pessoal que o sistema coleta, gera ou recebe. As três primeiras linhas são exemplos de um sistema de coleta de campo; apague-as ao preencher.

**Cabeçalho:** nome do sistema · unidade responsável · responsável técnico · orientador ou revisor · data da última revisão.

| Dado | Tipo | Finalidade | Base legal | Onde fica | Quem acessa | Retenção |
|---|---|---|---|---|---|---|
| Exemplo: nome e e-mail de quem coleta | Comum | *Login* e autoria de cada registro | Estudo por órgão de pesquisa (art. 7º, IV) | Banco do sistema | Coordenação e administrador | Enquanto durar o projeto; depois apagado |
| Exemplo: localização GPS de cada registro | Comum, mas revela a rotina de quem coleta | Análise espacial | Estudo por órgão de pesquisa (art. 7º, IV) | Plataforma de coleta e banco do sistema | Equipe do projeto | Publicada só agregada ou sem vínculo com quem coletou |
| Exemplo: foto do local | Pode conter rostos de terceiros | Evidência da coleta | Estudo por órgão de pesquisa (art. 7º, IV) | Armazenamento de arquivos do servidor | Equipe do projeto | Rostos borrados antes de qualquer publicação |

Como preencher cada coluna:

* **Tipo:** comum, sensível (saúde, origem racial, religião, biometria e os demais do art. 5º, II) ou de criança, adolescente ou idoso. Os dois últimos pedem cuidado extra e podem exigir RIPD.
* **Finalidade:** para que o dado serve, numa frase. Se não houver resposta, o dado sai do sistema.
* **Base legal:** a hipótese do art. 7º (ou do art. 11, para dados sensíveis). Na dúvida, consulte o encarregado.
* **Onde fica:** banco, arquivos, planilha, plataforma externa ou serviço de nuvem. Serviço externo entra também na lista de compartilhamento.
* **Quem acessa:** perfis do sistema e pessoas da equipe, nunca "todos".
* **Retenção:** prazo ou evento que encerra o uso, e o que acontece depois (apagar ou anonimizar).

Abaixo da tabela, registre também com quem os dados são compartilhados e por quê, se algum dado sai do Brasil (um serviço de nuvem no exterior, por exemplo) e se os critérios de RIPD foram atingidos, com o lugar do relatório.

## ⚖️ LGPD em uma página

* **Quem é quem:** titular é a pessoa a quem o dado se refere. Controlador é quem decide sobre o tratamento: num projeto institucional, a instituição. Professores, servidores e alunos agem sob a direção dela e, segundo a ANPD, não são controladores nem operadores. Operador é quem trata dados por conta do controlador, como um serviço contratado.
* **Encarregado:** o canal entre o controlador, os titulares e a ANPD. Seu nome e contato devem estar publicados e atualizados (Resolução CD/ANPD nº 18/2024).
* **Princípios que mais pesam no código** (art. 6º): finalidade, necessidade (coletar o mínimo), transparência, segurança, prevenção e responsabilização.
* **Bases legais usuais numa universidade pública** (art. 7º): execução de políticas públicas (III), cumprimento de obrigação legal (II) e estudos por órgão de pesquisa (IV), com anonimização sempre que possível. Para dados sensíveis, o equivalente de pesquisa está no art. 11, II, c.
* **Consentimento no setor público:** só quando a pessoa pode recusar de verdade, sem perder um serviço ou direito. O legítimo interesse deve ser evitado (Guia da ANPD para o Poder Público, v2.0).
* **Pesquisa:** para estudos em saúde pública, o art. 13 pede ambiente controlado e seguro, anonimização ou pseudonimização quando possível, nenhuma transferência a terceiros e resultados que não revelem dados pessoais. É uma boa régua para qualquer pesquisa com dados de pessoas.
* **Direitos do titular** (art. 18): confirmar se há tratamento, acessar, corrigir, anonimizar, bloquear ou eliminar dados desnecessários, portabilidade, saber com quem foram compartilhados e revogar o consentimento. O sistema precisa permitir que a equipe atenda esses pedidos.
* **Segurança** (art. 46): medidas técnicas e administrativas, da concepção à execução do sistema.

### Incidentes

O roteiro de resposta está no [Capítulo 8](../capitulos/08_evolucao_manutencao.md#resposta-a-incidentes). Do lado legal:

* o controlador comunica a ANPD e os titulares em **três dias úteis** quando o incidente pode trazer risco ou dano relevante (Resolução CD/ANPD nº 15/2024, arts. 6º e 9º);
* o risco é relevante quando o incidente pode afetar significativamente os titulares e envolve dados sensíveis, de crianças, adolescentes ou idosos, financeiros, de autenticação, protegidos por sigilo ou em larga escala (art. 5º);
* todo incidente fica registrado por **pelo menos cinco anos**, inclusive os que não foram comunicados (art. 10);
* quem comunica é o controlador. O papel da equipe é avisar quem decide, a equipe de resposta a incidentes e o encarregado assim que souber, porque o prazo corre a partir do conhecimento.

### Quando fazer um RIPD

O Relatório de Impacto à Proteção de Dados Pessoais descreve os riscos do tratamento e as salvaguardas. O guia da SGD/MGI (julho de 2026), apoiado na Resolução CD/ANPD nº 2/2022, usa esta regra:

* **obrigatório** quando há ao mesmo tempo um critério geral (larga escala, ou efeito significativo sobre direitos dos titulares) e um específico (tecnologia emergente, vigilância de área acessível ao público, decisão só automatizada ou criação de perfis, dados sensíveis ou de crianças, adolescentes ou idosos);
* **recomendado** quando há dois ou mais critérios específicos, mesmo sem um geral;
* **feito no início do planejamento**, para as salvaguardas estarem prontas antes do *deploy*.

Um sistema de câmeras com visão computacional que monitora pessoas num local de trabalho junta tecnologia emergente e vigilância, e merece um RIPD já na concepção.

## 🏛️ O que combinar com a área de TI

Num projeto institucional, os dados pertencem à instituição, e as normas internas costumam centralizar os serviços de TI e o *backup* numa unidade própria. Antes do *deploy*, combine por escrito com essa área:

* onde o sistema roda (servidor da instituição, máquina virtual ou nuvem) e quem administra o sistema operacional e as atualizações;
* domínio e certificado HTTPS;
* plano de *backup* formal, com retenção e teste de restauração;
* quem da equipe acessa o servidor e até quando (bolsistas saem);
* o contato da equipe de resposta a incidentes;
* quem é o encarregado e qual é o canal para pedidos de titulares;
* se um servidor próprio do grupo ou uma nuvem externa é aceito, e em que condições.

Procure também as normas da sua instituição sobre segurança da informação, governança de TI, *backup* e proteção de dados: elas podem pedir passos além deste roteiro.

## 🎯 Atividades

1. Preencha o inventário de dados de um projeto seu. Que dado ficou sem finalidade, e o que acontece se ele sair?
2. Passe um projeto seu pela porta de saída. Para cada "não", escreva a *issue* que o transforma em "sim".
3. Com os critérios do RIPD, decida se um aplicativo de frequência por reconhecimento facial numa sala de aula precisa de relatório, e por quê.

## 📚 Para saber mais

Páginas consultadas em dezembro de 2026.

* [Lei 13.709/2018 (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
* ANPD, [comunicação de incidente de segurança](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis) (Resolução CD/ANPD nº 15/2024)
* ANPD, [Guia Orientativo sobre tratamento de dados pelo Poder Público, v2.0](https://privacidade.unicamp.br/arquivo/uploads/guia-poder-publico-anpd-versao-final/)
* SGD/MGI, [Guia para elaboração de RIPD](https://www.gov.br/governodigital/pt-br/privacidade-e-seguranca/ppsi-2.0/arquivos/guia-para-elaboracao-de-ripds-v0-1-31072026.pdf) (julho de 2026)
* [OWASP Top 10:2025](https://owasp.org/Top10/2025/0x00_2025-Introduction/) e [OWASP ASVS](https://owasp.org/ASVS/)
