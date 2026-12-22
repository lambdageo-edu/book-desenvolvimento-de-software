# Testes e Validação

## ⚖️ Verificação e validação

Testar é parte de algo maior. Barry Boehm resumiu a diferença em duas perguntas:

| | Pergunta | Compara o software com | Exemplos |
|---|---|---|---|
| **Verificação** | Estamos construindo o produto **da maneira certa**? | A especificação | Revisão, análise estática, testes automatizados |
| **Validação** | Estamos construindo o **produto certo**? | A necessidade de quem vai usar | Protótipos, demonstrações, testes de aceitação e beta |

As duas podem discordar. Se o requisito diz que qualquer membro conclui qualquer tarefa, um sistema que faz exatamente isso passa na verificação. Se a equipe queria que só o responsável pudesse concluir, ele falha na validação: o erro está no requisito. Por isso a validação começa antes do código ([Capítulo 3](03_especificacao_requisitos.md)).

## 🧭 Defeito, erro e falha

Antes de falar em testes, vale distinguir três termos que costumam ser usados de forma intercambiável, mas que têm significados técnicos distintos (a distinção é detalhada por Avizienis e coautores, 2004):

* **Defeito (*fault*/*bug*)**: uma característica estática e incorreta do código-fonte, como uma linha escrita errada ou uma condição invertida.
* **Erro (*error*)**: um estado interno incorreto do sistema em tempo de execução, causado por um defeito ao ser exercitado.
* **Falha (*failure*)**: o comportamento observável e incorreto do sistema, visível para o usuário ou para outro sistema. É a consequência externa de um erro.

Um defeito pode existir no código por anos sem nunca causar uma falha, se o caminho de código que o contém nunca for exercitado com as condições certas. Testes automatizados existem justamente para aumentar a chance de descobrir defeitos **antes** que eles se tornem falhas em produção.

## 🔬 Inspeções e revisões

Nem todo defeito é encontrado executando o código. **Inspeções** e **revisões** ([Capítulo 5](05_implementacao_qualidade.md)) são técnicas de verificação estática, que analisam o código sem executá-lo, e são complementares aos testes: uma inspeção pode encontrar um problema de lógica que um teste mal escrito não cobriria, e vice-versa. Times maduros combinam as duas abordagens: revisão de código para design e lógica, análise estática para padrões mecânicos, e testes automatizados para comportamento em tempo de execução.

## 🔺 A pirâmide de testes

A **pirâmide de testes**, popularizada por Mike Cohn, organiza os testes automatizados em camadas conforme seu escopo, velocidade e custo de manutenção. No original de Cohn, as camadas se chamam [*unit*, *service* e *user interface*](https://martinfowler.com/articles/practical-test-pyramid.html); o desenho usa os nomes por escopo:

![Pirâmide de testes: muitos testes unitários na base, testes de integração no meio e poucos testes de sistema no topo.](diagramas/06-piramide-de-testes.svg){ .diagrama }

??? note "Código Mermaid do diagrama"
    ```text
    block-beta
        columns 6
        space:2 e2e["Sistema (E2E)<br/>poucos e lentos"]:2 space:2
        space:1 integ["Integração<br/>moderados"]:4 space:1
        unit["Unitários<br/>muitos, rápidos e isolados"]:6
    ```

* **Testes unitários** verificam uma unidade de código isolada (uma função, um método), sem dependências externas reais (banco de dados, rede). São rápidos, numerosos e baratos de manter: são a base da pirâmide.
* **Testes de integração** verificam a colaboração entre algumas unidades reais, ou entre a aplicação e uma dependência externa real (um banco de dados de teste, por exemplo).
* **Testes de sistema (ponta a ponta, ou E2E)** verificam o sistema completo, muitas vezes através de suas interfaces externas (API, UI), simulando um uso real de ponta a ponta. São os mais caros de escrever e manter, e os mais lentos de executar. Por isso devem ser relativamente poucos, cobrindo os fluxos mais críticos.

!!! warning "O antipadrão do 'cone de sorvete'"
    Um erro comum é ter muitos testes de ponta a ponta (lentos, frágeis, caros de manter) e poucos testes unitários, o oposto da pirâmide. Isso é chamado de "cone de sorvete", porque o formato é o da pirâmide virada de ponta-cabeça: a suíte de testes fica lenta, instável e cara de manter, exatamente o oposto do que se espera de uma boa suíte de testes.

!!! note "Nível e objetivo são coisas diferentes"
    Unitário, integração e sistema são **níveis**: dizem quanto do software o teste exercita. **Aceitação** é um **objetivo**: confirmar que o software atende ao que foi combinado. Um teste de aceitação pode ser escrito em mais de um nível.

## 🧪 Tipos de teste no ciclo de desenvolvimento

Além da divisão por escopo, testes também se distinguem por **quem** os executa e **quando**, ao longo do ciclo de vida:

* **Testes em desenvolvimento**: escritos e executados pelos próprios desenvolvedores, continuamente, enquanto o código é escrito: testes unitários, de integração e de sistema.
* **Testes de release**: executados por um time (ou processo automatizado) separado, validando uma versão candidata a ser lançada antes de ir para produção.
* **Testes de usuário**: envolvem usuários reais ou representantes do cliente, tipicamente perto do fim do ciclo:
    * **Teste alfa**: usuários selecionados testam o sistema no ambiente de desenvolvimento, com a equipe observando.
    * **Teste beta**: uma versão é liberada a um grupo maior de usuários reais, em seu próprio ambiente, coletando feedback antes do lançamento geral.
    * **Teste de aceitação**: o cliente (ou seu representante) valida formalmente que o sistema atende aos requisitos acordados, muitas vezes usando os próprios critérios de aceitação escritos junto com os requisitos ([Capítulo 3](03_especificacao_requisitos.md)).

**Teste de aceitação** e **teste de usabilidade** respondem a perguntas diferentes. O primeiro confere se o sistema faz o que foi combinado. O segundo confere se as pessoas conseguem fazer isso sem ajuda. O teste de usabilidade é tratado no fim deste capítulo.

### De critério de aceitação a teste

O formato *Dado/Quando/Então* (Gherkin), visto no [Capítulo 3](03_especificacao_requisitos.md), descreve um cenário que pode ser automatizado. Para a API de tarefas usada neste capítulo:

```gherkin
# language: pt
Funcionalidade: Conclusão de tarefas

  Cenário: Concluir uma tarefa existente
    Dado que existe a tarefa "Testar conclusão"
    Quando eu concluo essa tarefa
    Então ela aparece como concluída
```

Ferramentas como Behave ou pytest-bdd ligam cada linha do cenário a uma função. Sem elas, o mesmo roteiro pode organizar um teste comum, como faz `test_concluir_tarefa_muda_status` mais adiante.

## 🔴🟢🔵 Test-Driven Development (TDD)

TDD é uma prática (não apenas uma técnica de teste) em que o teste é escrito **antes** do código de produção, seguindo um ciclo curto e repetitivo:

1. **🔴 Red**: escreva um teste para uma funcionalidade que ainda não existe. Ele deve falhar (o código ainda não existe para satisfazê-lo).
2. **🟢 Green**: escreva o código mínimo necessário para o teste passar, sem se preocupar ainda com elegância.
3. **🔵 Refactor**: com o teste passando como rede de segurança, melhore o código ([Capítulo 5](05_implementacao_qualidade.md)) sem mudar seu comportamento externo.

A promessa do TDD não é "ter mais testes". É que escrever o teste primeiro força a pensar na interface e no comportamento esperado antes dos detalhes de implementação, e garante que todo código de produção tenha, desde o nascimento, um teste que o cubra.

---

## 🧑‍💻 Hands-on: testando uma API com pytest e FastAPI

Vamos aplicar os conceitos acima construindo e testando uma pequena **API de tarefas** com [FastAPI](https://fastapi.tiangolo.com/) e [pytest](https://docs.pytest.org/), a dupla mais usada hoje no ecossistema Python para esse tipo de projeto.

### Preparando o ambiente

```bash
mkdir api-tarefas && cd api-tarefas
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate

pip install fastapi "uvicorn[standard]" pytest httpx2 pytest-cov
```

!!! note "Por que `httpx2`?"
    O `TestClient` do FastAPI (usado nos testes abaixo) é construído sobre o `httpx2`. Ele é a continuação, sob nova manutenção, do projeto `httpx`, que hoje está com atividade limitada. É essa biblioteca que permite simular requisições à API sem precisar de um servidor rodando de verdade durante os testes. Instalar apenas o `httpx` (sem o `httpx2`) ainda funciona, mas gera um aviso de depreciação a cada execução da suíte de testes.

### A aplicação: `app/main.py`

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas")


class TarefaEntrada(BaseModel):
    titulo: str
    concluida: bool = False


class Tarefa(TarefaEntrada):
    id: int


_tarefas: dict[int, Tarefa] = {}
_proximo_id = 1


@app.post("/tarefas", response_model=Tarefa, status_code=201)
def criar_tarefa(dados: TarefaEntrada) -> Tarefa:
    global _proximo_id
    if not dados.titulo.strip():
        raise HTTPException(status_code=422, detail="Título não pode ser vazio")
    tarefa = Tarefa(id=_proximo_id, **dados.model_dump())
    _tarefas[tarefa.id] = tarefa
    _proximo_id += 1
    return tarefa


@app.get("/tarefas", response_model=list[Tarefa])
def listar_tarefas() -> list[Tarefa]:
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}", response_model=Tarefa)
def obter_tarefa(tarefa_id: int) -> Tarefa:
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


@app.patch("/tarefas/{tarefa_id}/concluir", response_model=Tarefa)
def concluir_tarefa(tarefa_id: int) -> Tarefa:
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    tarefa.concluida = True
    return tarefa
```

Não deixe de criar um `app/__init__.py` vazio para que `app` seja reconhecido como um pacote Python.

### Executando a API

Com o ambiente virtual ativo, na pasta `api-tarefas`:

```bash
uvicorn app.main:app --reload
```

`app.main:app` significa o objeto `app` do módulo `app/main.py`. A opção `--reload` reinicia o servidor quando o código muda, e serve só para desenvolvimento. Em outro terminal, crie e liste tarefas:

```bash
curl -i -X POST http://localhost:8000/tarefas \
  -H "Content-Type: application/json" -d '{"titulo": "Estudar HTTP"}'
curl http://localhost:8000/tarefas
```

O `-i` mostra o código e os cabeçalhos da resposta. Em `http://localhost:8000/docs` há uma página para experimentar a API pelo navegador. `Ctrl+C` encerra o servidor, e as tarefas, que estavam na memória, se perdem. Se os termos forem novos, veja o [apêndice sobre HTTP](../apendices/http_api.md).

### Os testes: `test_main.py`

```python
import pytest
from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def estado_limpo():
    main._tarefas.clear()
    main._proximo_id = 1


def test_criar_tarefa_retorna_201_e_id():
    resposta = client.post("/tarefas", json={"titulo": "Estudar pytest"})
    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["titulo"] == "Estudar pytest"
    assert corpo["concluida"] is False
    assert "id" in corpo


def test_criar_tarefa_com_titulo_vazio_retorna_422():
    resposta = client.post("/tarefas", json={"titulo": "   "})
    assert resposta.status_code == 422


def test_listar_tarefas_inclui_tarefa_criada():
    client.post("/tarefas", json={"titulo": "Ler capítulo 6"})
    resposta = client.get("/tarefas")
    assert resposta.status_code == 200
    titulos = [t["titulo"] for t in resposta.json()]
    assert "Ler capítulo 6" in titulos


def test_obter_tarefa_inexistente_retorna_404():
    resposta = client.get("/tarefas/9999")
    assert resposta.status_code == 404


def test_concluir_tarefa_muda_status():
    # Dado que existe a tarefa
    criada = client.post("/tarefas", json={"titulo": "Testar conclusão"}).json()
    # Quando eu concluo essa tarefa
    resposta = client.patch(f"/tarefas/{criada['id']}/concluir")
    # Então ela aparece como concluída
    assert resposta.status_code == 200
    assert resposta.json()["concluida"] is True
```

Repare que cada teste segue implicitamente o padrão **Arrange-Act-Assert**: prepara os dados de entrada, executa a ação sob teste, e verifica o resultado. É uma estrutura que vale a pena manter explícita mesmo quando o código não a nomeia.

Esses testes fazem requisições à API inteira, por meio do `TestClient`. São, portanto, **testes de API**, que atravessam rota, validação e regra juntas, e não testes unitários. Como a aplicação guarda as tarefas em memória, a *fixture* `estado_limpo` zera esse estado antes de cada teste, para que o resultado de um não dependa dos anteriores.

### Executando e medindo cobertura

```bash
pytest -v --cov=app --cov-report=term-missing
```

Saída esperada com Python 3.14 (em outras versões a contagem de instruções pode mudar; o tempo e a largura das colunas também variam):

```
test_main.py::test_criar_tarefa_retorna_201_e_id PASSED
test_main.py::test_criar_tarefa_com_titulo_vazio_retorna_422 PASSED
test_main.py::test_listar_tarefas_inclui_tarefa_criada PASSED
test_main.py::test_obter_tarefa_inexistente_retorna_404 PASSED
test_main.py::test_concluir_tarefa_muda_status PASSED

Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
app/__init__.py       0      0   100%
app/main.py          32      2    94%   41, 48
-----------------------------------------------
TOTAL                32      2    94%

5 passed in 1.12s
```

94% de cobertura é um bom resultado, mas repare que o relatório aponta exatamente **quais** linhas não foram exercitadas (`Missing: 41, 48`). A linha 41 é o retorno de sucesso de `obter_tarefa`: nenhum teste busca por `id` uma tarefa que existe. A linha 48 é o erro 404 de `concluir_tarefa`: nenhum teste tenta concluir uma tarefa inexistente. A cobertura conta qualquer execução da linha, direta ou indireta, portanto uma linha listada como `Missing` não foi executada por teste algum. Esse é o valor de medir cobertura: não é uma meta a perseguir por si só, mas um mapa de quais partes do comportamento ainda não têm uma rede de segurança.

!!! danger "Cobertura alta não é sinônimo de bons testes"
    100% de cobertura significa apenas que toda linha foi **executada** por algum teste, e não que o comportamento foi **verificado** corretamente. É possível ter cobertura total com testes que não fazem nenhuma asserção significativa. Use cobertura para encontrar código não testado, nunca como meta isolada de qualidade.

### Praticando TDD nesta API

Com a API montada, como exercício de TDD, tente adicionar um endpoint `DELETE /tarefas/{tarefa_id}` seguindo o ciclo Red-Green-Refactor:

1. **Red**: escreva `test_deletar_tarefa_remove_da_lista`, chamando um endpoint que ainda não existe.
2. **Green**: implemente o `DELETE /tarefas/{tarefa_id}` da forma mais simples possível para o teste passar.
3. **Refactor**: revise o código à luz das práticas de clean code do Capítulo 5.

## 🤖 Testes gerados por IA

Assistentes de codificação são cada vez mais usados para gerar testes automaticamente a partir do código de produção, uma forma rápida de aumentar a cobertura numérica. O alerta acima vale com ainda mais força nesse caso: um teste gerado a partir do código existente tende a **confirmar o que o código já faz**, inclusive quando o código tem um defeito, em vez de verificar o que o código **deveria** fazer segundo o requisito. É o oposto do espírito do TDD (visto acima), em que o teste nasce do requisito, antes do código existir.

Isso não invalida o uso de IA para gerar testes. Apenas desloca a responsabilidade do desenvolvedor: ler e validar cada teste gerado contra o comportamento esperado (não contra o comportamento atual do código) continua sendo indispensável antes de aceitar a mudança na suíte.

## 🔐 Da história de abuso ao teste

O [Capítulo 3](03_especificacao_requisitos.md) registrou uma história de abuso: títulos enormes esgotando a memória do servidor. Vamos tratá-la com o ciclo do TDD. Primeiro, o teste, acrescentado a `test_main.py`:

```python
@pytest.mark.parametrize("tamanho, status", [(200, 201), (201, 422)])
def test_limite_do_titulo(tamanho, status):
    resposta = client.post("/tarefas", json={"titulo": "a" * tamanho})
    assert resposta.status_code == status
    assert len(client.get("/tarefas").json()) == (1 if status == 201 else 0)
```

Ao rodar `pytest`, o caso de 201 caracteres falha: a API ainda o aceita. Agora a correção em `app/main.py`, que substitui a classe `TarefaEntrada` pela versão com limite ([Capítulo 5](05_implementacao_qualidade.md)):

```python
from typing import Annotated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StringConstraints

app = FastAPI(title="API de Tarefas")

Titulo = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=200),
]


class TarefaEntrada(BaseModel):
    titulo: Titulo
    concluida: bool = False
```

Em `criar_tarefa`, as duas linhas do `if not dados.titulo.strip()` podem ser removidas, porque o modelo já recusa título vazio ou só com espaços. Os testes confirmam: os anteriores continuam passando e os dois novos também.

O limite impede que um título enorme seja **armazenado**, mas o servidor ainda lê a requisição inteira antes de validá-la. Limitar o tamanho do corpo e a quantidade de requisições é tarefa do servidor ou do *proxy* à frente dele, e essa parte do risco continua aberta.

## 🎲 Como escolher os casos de teste

Não é possível testar todas as entradas. Projetar casos de teste é escolher poucos que tenham boa chance de revelar defeitos. Há dois pontos de partida, que se completam:

* **Caixa-preta**: os casos vêm do requisito, sem olhar o código;
* **Caixa-branca**: os casos vêm da estrutura do código, para exercitar linhas e desvios ainda não percorridos. A cobertura, vista acima, ajuda aqui (a opção `--cov-branch` mede também os desvios).

### Partição de equivalência e valores-limite

A **partição de equivalência** divide as entradas em classes que o sistema deve tratar do mesmo jeito: basta um representante de cada uma. A **análise de valores-limite** acrescenta as bordas entre as classes, onde se concentram erros como trocar `<` por `<=` (MYERS; SANDLER; BADGETT, 2011). Para o título, contado sem os espaços das pontas:

| Classe | Esperado | Valores escolhidos |
|---|---|---|
| Vazio | 422 | `""` e só espaços |
| De 1 a 200 caracteres | 201 | 1 e 200 |
| Mais de 200 | 422 | 201 |

```python
@pytest.mark.parametrize(
    "titulo, status",
    [("", 422), ("   ", 422), ("a", 201), ("a" * 200, 201), ("a" * 201, 422)],
)
def test_classes_e_limites_do_titulo(titulo, status):
    resposta = client.post("/tarefas", json={"titulo": titulo})
    assert resposta.status_code == status
```

Quando o comportamento depende do estado, as combinações vêm do diagrama de estados ([Capítulo 4](04_projeto_arquitetura.md)). No TaskFlow há três estados e quatro ações: doze combinações, das quais só quatro são permitidas. Testar as recusadas é tão importante quanto testar as aceitas.

### Dublês de teste

Às vezes uma dependência é lenta, cara ou tem efeitos que não se quer no teste, como enviar uma mensagem. Um **dublê de teste** ocupa o lugar dela. O termo, de Gerard Meszaros, cobre variações: um *stub* devolve respostas prontas; um *fake* funciona de forma simplificada, como um banco em memória; um *spy* registra como foi chamado; um *mock* é programado com as chamadas que espera receber. No exemplo abaixo, que não faz parte do TaskFlow, um *spy* substitui o `Notificador` do [Capítulo 4](04_projeto_arquitetura.md):

```python
class NotificadorEspiao:
    def __init__(self):
        self.avisos = []

    def avisar(self, login, mensagem):
        self.avisos.append((login, mensagem))


def atribuir(tarefa, login, notificador):
    tarefa["responsavel"] = login
    notificador.avisar(login, f"Você agora responde por: {tarefa['titulo']}")


def test_atribuir_avisa_o_responsavel():
    espiao = NotificadorEspiao()
    atribuir({"titulo": "Publicar"}, "bia", espiao)
    assert espiao.avisos == [("bia", "Você agora responde por: Publicar")]
```

Isso é possível porque `atribuir` recebe o notificador em vez de criá-lo (inversão de dependência). Use dublês com parcimônia: um teste cheio deles pode passar enquanto as peças reais não se entendem, e por isso os testes de integração continuam necessários.

### Regressão e desempenho

Uma **regressão** é algo que funcionava e deixou de funcionar depois de uma mudança. **Testar a regressão** é repetir os testes a cada mudança, o que a suíte automatizada faz no pipeline ([Capítulo 7](07_integracao_entrega_continua.md)). Ao corrigir um defeito, escreva primeiro um teste que o reproduza: ele ajuda a impedir que volte.

Os testes deste capítulo verificam o que a API responde, não a rapidez. Um requisito como "95% das respostas em menos de 300 ms sob certa carga" ([Capítulo 3](03_especificacao_requisitos.md)) pede **teste de carga**, com ferramentas como [Locust](https://locust.io/) ou [k6](https://grafana.com/docs/k6/latest/), em um ambiente parecido com o de produção.

## 🧱 Testes com banco e permissões: o TaskFlow

Quando a API ganha persistência e usuários, os testes mudam em dois pontos. O código abaixo é do [TaskFlow](https://github.com/lambdageo-edu/taskflow).

**Cada teste precisa do seu próprio banco.** Se todos escrevem no mesmo arquivo, o resultado de um depende da ordem dos outros. A *fixture* de `tests/conftest.py` usa a pasta temporária do pytest (`tmp_path`) e já deixa o cliente autenticado:

```python
@pytest.fixture
def client(tmp_path, monkeypatch):
    # Cada teste usa um banco novo, em uma pasta temporária.
    monkeypatch.setenv("TAREFAS_DB", str(tmp_path / "teste.db"))
    with TestClient(app) as cliente:
        autenticar(cliente)
        yield cliente
```

O `with` executa o código de inicialização da aplicação, que cria as tabelas.

**O que é proibido precisa de teste.** Um teste só com o dono do projeto passaria mesmo que a API não conferisse permissão alguma. Por isso a *fixture* `equipe` cria quatro pessoas: Ana é dona de um projeto, Bia e Caio são membros e Davi está fora.

```python
def test_quem_esta_fora_nao_ve_nem_altera(equipe):
    como, _, url, tarefa = equipe
    assert como("davi").get(url).status_code == 404
    assert como("davi").get(tarefa).status_code == 404
    assert como("davi").post(url, json={"titulo": "invadir"}).status_code == 404
    assert como("davi").post(f"{tarefa}/iniciar").status_code == 404
    assert como("davi").get("/projetos").json() == []
```

Cada código de erro responde a uma pergunta diferente, e cada um tem os seus testes:

| Resposta | Situação |
|---|---|
| 401 | Não se sabe quem está pedindo: sem token, com token inválido ou expirado |
| 404 | O recurso não existe **para quem pede** |
| 403 | A pessoa é membro, mas não pode fazer isso |
| 409 | O pedido é permitido, mas não cabe no estado atual |

Vale procurar também o caminho indireto: `test_nao_alcanca_tarefa_por_outro_projeto` confere que Davi, dono do próprio projeto, não alcança a tarefa de Ana trocando o número na URL.

## 👀 Teste de usabilidade

Os testes automatizados verificam o que o software faz. Eles não dizem se uma pessoa consegue usá-lo. Uma tela pode passar em todos os testes e ainda assim fazer quem chega pela primeira vez desistir. O **teste de usabilidade** é a validação feita com gente: pessoas do público real recebem tarefas concretas, e a equipe observa onde elas conseguem, hesitam ou desistem.

O [Capítulo 3](03_especificacao_requisitos.md) mostra como avaliar uma interface **sem** usuários, com heurísticas. As duas avaliações se completam: as heurísticas são baratas e encontram problemas cedo; o teste com pessoas encontra o que a equipe, por conhecer o sistema, não consegue mais enxergar.

### Quando e com quem

- **Cedo e repetido.** Dá para testar um protótipo de papel, um protótipo navegável ou o sistema pronto. Quanto mais cedo, mais barata a correção.
- **Cerca de cinco pessoas por rodada.** Em testes qualitativos, as primeiras pessoas já revelam a maior parte dos problemas graves. Depois vale corrigir e fazer outra rodada, em vez de chamar vinte pessoas para ver os mesmos problemas (Nielsen, 2000). Para **comparar números** entre versões com alguma confiança, são precisas mais pessoas, perto de vinte.
- **Do público real.** Colegas do projeto já sabem onde fica cada coisa. Uma pessoa que nunca usou o sistema mostra o que ele comunica sozinho. Guarde um cadastro simples dos participantes (perfil, contato, experiência com sistemas parecidos) para formar as próximas rodadas e para ler os resultados.
- **Retribua o tempo.** Um teste toma cerca de uma hora da pessoa. É comum oferecer algo em troca, como um brinde, um período de uso gratuito ou o custo do transporte.

### Formatos e objetivos

Três escolhas definem o formato do teste:

| Escolha | Opções | Quando usar |
|---|---|---|
| **Supervisão** | **Moderado**: alguém conduz e observa ao vivo. **Não moderado**: a pessoa faz sozinha, guiada por uma plataforma que registra tela e respostas | O moderado rende mais: dá para ouvir o raciocínio e perguntar depois. O não moderado é mais rápido e alcança mais gente |
| **Local** | **Presencial** ou **remoto** (por videochamada, com a pessoa compartilhando a tela) | O remoto alcança pessoas de qualquer lugar, mas pede ambiente silencioso, boa conexão, câmera e microfone. O presencial cria mais vínculo e controla melhor o ambiente, mas limita a quem está perto |
| **Objetivo** | **Exploratório**: entender como as pessoas pensam o problema, cedo, muitas vezes com protótipo de baixa fidelidade. **Avaliativo**: verificar se as pessoas conseguem fazer tarefas em um desenho já definido. **Comparativo**: escolher entre duas soluções | O avaliativo é o mais comum. No comparativo, duas alternativas bastam; mais que isso confunde a análise |

O **teste A/B** é uma forma de teste comparativo feita em produção: parte das pessoas vê a versão A, parte vê a B, e se mede qual leva mais gente a concluir a tarefa. Ele mostra **o que** acontece em grande escala, mas não **por que**. O teste moderado mostra o porquê com poucas pessoas. Os dois se complementam.

### O que testar

Não é preciso testar tudo. Um login comum, que as pessoas fazem todo dia, raramente revela algo. Para cada tarefa candidata, pergunte: **por que quero testar isto?** Três respostas costumam justificar a tarefa:

- **A equipe não tem certeza** de que o caminho é claro. Mesmo uma dúvida pequena merece ir para o teste.
- **Há mais de um caminho** para o mesmo objetivo. Por exemplo, criar uma tarefa pelo botão "Nova tarefa" ou clicando direto na coluna do quadro. O teste mostra qual caminho as pessoas procuram primeiro.
- **Algo mudou** e é preciso saber se ficou melhor que a versão anterior ou que a de um concorrente.

A resposta vira o **objetivo** da tarefa, que guia o que observar e como medir.

### Planejar

Escreva o roteiro antes, para não improvisar na hora. Para cada tarefa, registre:

| Campo | Exemplo |
|---|---|
| **Objetivo** | Saber se as pessoas encontram como atribuir uma tarefa a alguém |
| **Cenário** (o que se diz à pessoa) | "A Bia vai cuidar do cartaz do evento. Deixe isso registrado no sistema." |
| **Critério de sucesso** | A tarefa aparece atribuída à Bia, sem ajuda |
| **Tempo de referência** | O tempo que alguém da equipe leva, com calma, cronometrado: por exemplo, 1 min 30 s |
| **Complexidade esperada** | Simples, moderada ou complexa (algo próprio deste sistema, que a pessoa não conhece de outros) |
| **Ponto de partida** | A tela ou o link do protótipo onde a tarefa começa |

O **cenário** conta uma situação e não entrega a resposta. "Clique em Atribuir e escolha a Bia" testa se a pessoa sabe ler. "Deixe registrado que a Bia vai cuidar do cartaz" testa se a interface mostra o caminho. Evite usar no cenário as mesmas palavras dos botões.

Comece por uma tarefa simples, de aquecimento, para a pessoa se acostumar. Em seguida venham as tarefas que mais importam, enquanto ela está atenta. As tarefas complexas são as que mais interessam testar.

Se o teste for com um protótipo, prepare o caminho completo, com os campos já preenchidos quando a ferramenta não deixa digitar, e avise a pessoa dessas limitações no início. Antes da primeira sessão, faça um **teste piloto** com um colega para achar telas faltando, cenários ambíguos e falhas de gravação.

### Conduzir

Uma sessão moderada costuma ter quatro momentos:

1. **Acolher.** Uma conversa breve para a pessoa ficar à vontade. Explique a dinâmica e diga com clareza: **"estamos testando o sistema, não você; não existe resposta errada."** Peça o consentimento para gravar.
2. **Pedir que pense em voz alta.** Durante as tarefas, a pessoa fala o que procura, o que espera e o que estranha. Frases como "acho que é aqui... talvez" revelam dúvidas que o resultado final esconde.
3. **Não ajudar.** Quem conduz não dá dicas, não explica a tela e controla as próprias reações: um suspiro ou um sorriso já dizem se o caminho está certo. Se a pessoa perguntar "é aqui?", devolva: "o que você acha?". Se ela empacar de vez, registre a tarefa como não concluída e siga para a próxima.
4. **Perguntar no fim de cada tarefa** se ela acha que concluiu, **sem confirmar**. Uma pessoa que termina mas não tem certeza de que deu certo indica falta de retorno da interface. A falta de uma mensagem de confirmação, por exemplo, costuma aparecer assim.

Enquanto isso, um **observador** anota hesitações, erros, caminhos inesperados e expressões de surpresa ou frustração. A **gravação** (tela, voz e, se possível, rosto) evita depender da memória depois de cinco sessões e permite rever trechos com a equipe.

Ao final, faça a **conversa pós-teste**: pergunte o que a pessoa achou, o que mudaria e o que motivou momentos observados ("você parou um pouco nesta tela; o que estava procurando?"). Só então vale contar o que se queria testar e mostrar os caminhos que ela não usou. Conclua com um questionário curto, como o SUS.

Muitas vezes a pessoa segue um caminho que a equipe não previu, porque traz o hábito de outro sistema que usa. Isso não é um erro dela. É a **lei de Jakob** ([Capítulo 3](03_especificacao_requisitos.md)) em ação, e um bom motivo para oferecer esse caminho também.

### Medir

Registre cada combinação de pessoa e tarefa: quem conduziu, quem participou, a data e as medidas.

| Medida | O que indica |
|---|---|
| **Sucesso** (concluiu sem ajuda?) | Eficácia. A taxa por tarefa é a medida mais importante |
| **Tempo** comparado ao de referência | Eficiência. Um tempo muito acima aponta onde a pessoa se perdeu |
| **Erros e caminhos desviados** | Onde a interface induz ao engano |
| **Certeza de ter concluído** | Se a interface dá retorno suficiente |
| **Cliques ou teclado** | Como a pessoa navega; quem usa Tab e Enter precisa que o teclado funcione |
| **Satisfação** | Como a pessoa se sentiu: uma escala simples por tarefa e o SUS no fim |

O **SUS** tem dez afirmações respondidas de 1 (discordo totalmente) a 5 (concordo totalmente), alternando positivas e negativas. Para calcular a nota: em cada item ímpar, subtraia 1 da resposta; em cada item par, subtraia a resposta de 5; some tudo e multiplique por 2,5. A nota vai de 0 a 100 e **não é uma porcentagem**. A média observada em muitos estudos fica perto de 68, e a nota serve sobretudo para comparar duas versões do mesmo sistema.

Ao lado dos números, guarde **citações literais** e observações. "Vou em Projetos, né? Talvez..." diz mais sobre um rótulo ambíguo do que um tempo de 49 segundos.

### Analisar

1. **Junte as observações por problema**, não por pessoa. "Três de cinco procuraram 'Atribuir' dentro do menu ⋯" é um problema; cinco anotações soltas não são.
2. **Dê uma gravidade** a cada problema, com a mesma escala de 0 a 4 da avaliação heurística ([Capítulo 3](03_especificacao_requisitos.md)). Considere quantas pessoas foram afetadas e se o problema impediu a tarefa.
3. **Corrija primeiro o que impediu tarefas**, depois o que atrasou, e por fim o que é cosmético.
4. **Faça outra rodada** com pessoas novas para confirmar que a correção resolveu sem criar outro problema.

Um problema visto em uma única pessoa não deve ser descartado, mas merece atenção na rodada seguinte. Elogios também contam: mostram o que não deve ser mexido.

!!! warning "Ética e dados pessoais"
    Explique o objetivo do teste, peça **consentimento por escrito** para gravar e diga que a pessoa pode parar quando quiser. Gravações e cadastros são dados pessoais: guarde-os com acesso restrito, use-os só para o estudo e apague-os quando não forem mais necessários, como pede a LGPD. Se os resultados forem para uma **pesquisa acadêmica** publicada, verifique se o estudo precisa passar por um Comitê de Ética em Pesquisa (Resolução CNS nº 510/2016).

### Teste de usabilidade de uma API

O TaskFlow não tem tela, mas tem usuários: as pessoas que desenvolvem clientes para ele. A mesma técnica vale para a **experiência de desenvolvedor**. Dê a alguém que não conhece a API só a documentação e um cenário:

> "Usando apenas a documentação, crie um projeto, adicione uma tarefa e atribua essa tarefa a outra pessoa."

Peça que pense em voz alta e observe:

- o **tempo até a primeira chamada bem-sucedida**;
- onde a documentação faltou ou confundiu;
- quais mensagens de erro ajudaram a corrigir o pedido e quais não ajudaram (um `422` que aponta o campo errado ajuda; um `400` sem explicação, não).

A análise segue igual: agrupar problemas, dar gravidade e corrigir a documentação, os nomes ou as mensagens antes da próxima rodada.

### Modelo de roteiro

Um roteiro de uma página ajuda a manter todas as sessões iguais:

| Parte | Conteúdo |
|---|---|
| **Objetivo do teste** | O que se quer descobrir nesta rodada |
| **Participantes** | Perfil procurado, quantas pessoas, como foram convidadas e o que recebem em troca |
| **Formato** | Moderado ou não; presencial ou remoto; protótipo ou sistema; o que será gravado |
| **Abertura** | Apresentação, "testamos o sistema, não você", pensar em voz alta, consentimento |
| **Tarefas** | Para cada uma: cenário, critério de sucesso, tempo de referência, ponto de partida |
| **Fechamento** | Perguntas pós-teste, SUS, agradecimento |
| **Registro** | Planilha com uma linha por pessoa e tarefa: sucesso, tempo, erros, certeza, satisfação e observações |

---

## 🎯 Atividades

1. Rode a suíte de testes deste capítulo localmente e confirme os mesmos resultados de cobertura.
2. Complete o exercício de TDD acima (endpoint `DELETE`) e verifique se a cobertura de `app/main.py` sobe.
3. Escreva os dois testes que faltam, um para buscar uma tarefa existente e outro para concluir uma tarefa inexistente, e confirme que essas linhas deixam de aparecer em `Missing`. (Os números das linhas mudam depois da correção do título.)
4. Classifique um bug real que você já enfrentou (em qualquer projeto) em termos de defeito, erro e falha, conforme a distinção do início deste capítulo.
5. Um cadastro exige senha de 15 a 128 caracteres. Liste as classes de equivalência e os valores-limite e escreva o teste parametrizado.
6. Escreva um teste para as doze combinações de estado e ação do TaskFlow. Quantas devem responder 409?
7. Dê um exemplo, de um sistema que você conhece, que passaria na verificação e falharia na validação.
8. Escolha um sistema que você usa e escreva o roteiro de um teste de usabilidade com três tarefas. Para cada uma, responda "por que quero testar isto?" e escreva um cenário que não use as palavras dos botões.
9. Aplique esse roteiro com duas pessoas que nunca usaram o sistema, uma conduzindo e outra observando. Junte os problemas encontrados e dê uma gravidade a cada um.
10. Faça o teste de experiência de desenvolvedor com a API do TaskFlow: uma pessoa de outro grupo tenta criar um projeto e atribuir uma tarefa usando só a documentação. Meça o tempo até a primeira chamada bem-sucedida e liste o que precisa mudar na documentação ou nas mensagens de erro.

## 📚 Para saber mais

* SOMMERVILLE, Ian. *Engenharia de Software*. 10. ed. — Capítulo 8.
* COHN, Mike. *Succeeding with Agile*. Addison-Wesley, 2009 (origem da pirâmide de testes).
* BECK, Kent. *Test-Driven Development: By Example*. Addison-Wesley, 2002.
* BOEHM, Barry W. *Verifying and Validating Software Requirements and Design Specifications*. IEEE Software, 1(1), 1984.
* MYERS, Glenford J.; SANDLER, Corey; BADGETT, Tom. *The Art of Software Testing*. 3. ed. Wiley, 2011.
* FOWLER, Martin. *Test Double* — [martinfowler.com](https://martinfowler.com/bliki/TestDouble.html)
* MESZAROS, Gerard. *xUnit Test Patterns*. Addison-Wesley, 2007.
* VOCKE, Ham. *The Practical Test Pyramid* — [martinfowler.com](https://martinfowler.com/articles/practical-test-pyramid.html)
* Documentação oficial: [pytest](https://docs.pytest.org/), [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/)
* KRUG, Steve. *Rocket Surgery Made Easy: The Do-It-Yourself Guide to Finding and Fixing Usability Problems*. New Riders, 2010.
* RUBIN, Jeffrey; CHISNELL, Dana. *Handbook of Usability Testing*. 2. ed. Wiley, 2008.
* NIELSEN, Jakob. *Why You Only Need to Test with 5 Users*, 2000 — [nngroup.com](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/)
* NIELSEN, Jakob. *Thinking Aloud: The #1 Usability Tool*, 2012 — [nngroup.com](https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/)
* BROOKE, John. *SUS: A quick and dirty usability scale*, 1996.
* SAURO, Jeff; LEWIS, James R. *Quantifying the User Experience*. 2. ed. Morgan Kaufmann, 2016.
* BRASIL. Conselho Nacional de Saúde. *Resolução nº 510, de 7 de abril de 2016* (ética em pesquisa nas Ciências Humanas e Sociais).
* AVIZIENIS, Algirdas; LAPRIE, Jean-Claude; RANDELL, Brian; LANDWEHR, Carl. *Basic Concepts and Taxonomy of Dependable and Secure Computing*. IEEE Transactions on Dependable and Secure Computing, 1(1), 2004.
