# Python Web Lab

Material para uma dinâmica de integração entre um painel pronto e seis APIs Flask desenvolvidas pelos grupos.

## Estrutura

```text
python-web-lab/
├── server/           # servidor Flask do painel do professor (frontend + endpoints de configuração)
├── apis/             # implementações de referência das seis APIs (gitignored, não vai para os alunos)
├── exemplo/          # exemplo mínimo de API Flask + cliente requests, para mostrar em sala
└── README.md         # inclui as instruções do projeto e o enunciado do desafio com os contratos
```

Veja `server/README.md` para detalhes de instalação, execução e publicação do painel.

## Ambiente virtual único

O projeto usa um único `.venv` na raiz, compartilhado pelo painel e pelas
APIs de referência:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt -r server\requirements.txt
```

`.venv/` está no `.gitignore` e não deve ser versionado.

## Executando o painel

```powershell
.\run-server.ps1
```

Ou manualmente, a partir da raiz do repositório:

```powershell
.venv\Scripts\python.exe server\app.py
```

Acesse:

```text
http://localhost:8000
```

Antes da aula, defina os códigos de alteração de cada grupo em
`server/data/groups.json` (veja `server/README.md`).

## Executando as APIs de referência

```powershell
.\run-apis.ps1
```

O script abre uma janela para cada API, usando o `.venv` do projeto:

```text
python apis/grupo_1_loja.py          # porta 5001
python apis/grupo_2_restaurante.py   # porta 5002
python apis/grupo_3_agenda.py        # porta 5003
python apis/grupo_4_biblioteca.py    # porta 5004
python apis/grupo_5_estoque.py       # porta 5005
python apis/grupo_6_tarefas.py       # porta 5006
```

`apis/` e `run-apis.ps1` estão no `.gitignore`: são as soluções de
referência e não devem ir para o repositório entregue aos alunos.

## Observações

- Os dados das APIs de referência são perdidos quando o servidor é reiniciado.
- Não há autenticação de usuário; apenas o código de alteração protege a URL de cada grupo no painel.
- As APIs em `apis/` são implementações de referência. Para a atividade, remova ou mantenha fora do repositório entregue aos alunos os arquivos das soluções.
- As URLs configuradas no painel ficam salvas em `server/data/groups.json`, compartilhadas entre todos que acessam o painel (não é `localStorage` por navegador).
- Um painel HTTPS só pode chamar APIs publicadas por HTTPS.

---

# Desafio: construa a API do seu grupo

Bem-vindos ao desafio da aula! Cada grupo vai implementar, em Python com
Flask, a API de um sistema diferente. Quando estiver pronta, essa API vai
ser conectada ao vivo, no projetor, a um painel único que todos os grupos
compartilham. Ou seja: se o contrato do seu grupo não for seguido à risca,
vai dar pra ver na hora, com todo mundo olhando.

## Objetivo

Implementar, em um único arquivo Python, uma API Flask que:

- siga exatamente o contrato do seu grupo (nomes de campos, rotas, métodos
  HTTP e códigos de status);
- mantenha os dados em memória (sem banco de dados);
- rode localmente e depois seja publicada em uma URL HTTPS pública.

Cada grupo deve seguir **apenas o contrato do seu próprio grupo**, na seção
correspondente mais abaixo — não é necessário, nem justo, olhar a
implementação dos outros grupos.

## Como a dinâmica funciona

1. O professor mostra o painel funcionando com uma implementação de
   referência, para todo mundo entender o que precisa ser entregue.
2. Cada grupo recebe o contrato da sua API e um código de alteração único.
3. O grupo implementa a API em um único arquivo Python, com os dados em
   memória.
4. O grupo testa a API localmente (por exemplo, com a biblioteca
   `requests` — veja o exemplo em `exemplo/`).
5. O grupo publica a porta local em uma URL HTTPS, por exemplo com um
   túnel do Cloudflare:

   ```bash
   cloudflared tunnel --url http://localhost:5000
   ```

   As implementações usam `flask-cors`, portanto aceitam chamadas do
   painel. Para restringir a origem:

   ```python
   CORS(app, origins=['https://dominio-do-painel.example'])
   ```

6. O grupo salva essa URL no painel, usando o código de alteração
   recebido do professor:

   ```http
   PUT /api/groups/{numero_do_grupo}/url
   Content-Type: application/json

   { "url": "https://sua-api.trycloudflare.com", "code": "codigo-do-grupo" }
   ```

   Alternativamente, o grupo pode apenas informar a URL ao professor, que
   cola no widget correspondente.

7. O professor abre o widget do grupo no painel, projetado para a turma, e
   usa a miniaplicação normalmente: cadastra produtos, cria pedidos,
   agenda horários etc., dependendo do sistema do grupo.
8. Qualquer erro de integração (rota errada, campo faltando, status
   incorreto, CORS bloqueado) aparece imediatamente na área **Última
   requisição** do painel — é assim que o contrato é validado na prática.

## Regras gerais (valem para todos os grupos)

Todas as APIs devem:

- receber e devolver JSON;
- permitir CORS para a origem do painel (use `flask-cors`);
- manter os dados em memória — não é necessário banco de dados nem
  persistência em arquivo;
- usar os nomes de campos **exatamente** como especificados no contrato do
  grupo (maiúsculas/minúsculas incluídas);
- usar os códigos de status HTTP indicados em cada rota;
- implementar `GET /health`, respondendo:

  ```json
  {
    "status": "ok",
    "group": 1,
    "api": "store"
  }
  ```

  Troque `group` pelo número do seu grupo e `api` pelo nome combinado para
  a sua API (indicado em cada contrato abaixo).

## Critério de sucesso

No fim da aula, o widget do seu grupo no painel deve funcionar de ponta a
ponta: listar dados, criar registros, atualizar status e tratar os erros
esperados (`400`, `404`, `409`, conforme o contrato) sem quebrar a
interface nem precisar de nenhum ajuste no frontend.

## Grupo 1: Loja virtual

`GET /health` deve responder com `"group": 1` e `"api": "store"`.

### `GET /products`

Retorna `200` com uma lista:

```json
[
  { "id": 1, "name": "Fone de Ouvido", "price": 129.90, "stock": 8 }
]
```

### `GET /cart`

```json
{
  "items": [
    {
      "product_id": 1,
      "name": "Fone de Ouvido",
      "quantity": 2,
      "unit_price": 129.90,
      "subtotal": 259.80
    }
  ],
  "total_items": 2,
  "total_price": 259.80
}
```

### `POST /cart/items`

Entrada:

```json
{ "product_id": 1, "quantity": 2 }
```

Retorna o carrinho atualizado com `201`. Produto inexistente retorna `404`; quantidade inválida retorna `400`; estoque insuficiente retorna `409`.

### `DELETE /cart/items/{product_id}`

Remove o produto e retorna o carrinho atualizado com `200`. Item inexistente retorna `404`.

### `DELETE /cart`

Esvazia o carrinho e retorna sua representação vazia com `200`.

## Grupo 2: Restaurante

`GET /health` deve responder com `"group": 2` e o valor de `api` combinado para este grupo.

### `GET /menu`

```json
[
  { "id": 1, "name": "Hambúrguer", "price": 28.00, "category": "Pratos" }
]
```

### `GET /orders`

Retorna a lista de pedidos.

### `POST /orders`

Entrada:

```json
{
  "table": 4,
  "items": [
    { "menu_item_id": 1, "quantity": 2 }
  ]
}
```

Resposta `201`:

```json
{
  "id": 1,
  "table": 4,
  "items": [
    {
      "menu_item_id": 1,
      "name": "Hambúrguer",
      "quantity": 2,
      "unit_price": 28.00,
      "subtotal": 56.00
    }
  ],
  "total": 56.00,
  "status": "received"
}
```

### `PATCH /orders/{id}/status`

Entrada:

```json
{ "status": "preparing" }
```

Estados: `received`, `preparing`, `ready` e `delivered`. Não é permitido voltar para um estado anterior. Conflito retorna `409`.

## Grupo 3: Agenda

`GET /health` deve responder com `"group": 3` e o valor de `api` combinado para este grupo.

### `GET /slots`

Aceita `date` e `professional` como query parameters.

```json
[
  {
    "date": "2026-08-25",
    "time": "14:00",
    "professional": "Dra. Ana",
    "available": true
  }
]
```

### `GET /appointments`

Retorna a lista de agendamentos.

### `POST /appointments`

```json
{
  "professional": "Dra. Ana",
  "date": "2026-08-25",
  "time": "14:00",
  "patient": "Carlos"
}
```

Retorna o agendamento com `id` e status `201`. Horário ocupado retorna `409`.

### `DELETE /appointments/{id}`

Cancela o agendamento e retorna `204`. Agendamento inexistente retorna `404`.

## Grupo 4: Biblioteca

`GET /health` deve responder com `"group": 4` e o valor de `api` combinado para este grupo.

### `GET /books`

Aceita `q` para pesquisar por título ou autor.

```json
[
  { "id": 1, "title": "Clean Code", "author": "Robert C. Martin", "available": true }
]
```

### `GET /loans`

Retorna os empréstimos ativos.

### `POST /loans`

```json
{ "book_id": 1, "user": "João" }
```

Retorna `201`. Livro indisponível retorna `409`.

### `POST /returns`

```json
{ "book_id": 1 }
```

Remove o empréstimo e torna o livro disponível. Empréstimo inexistente retorna `404`.

## Grupo 5: Estoque

`GET /health` deve responder com `"group": 5` e o valor de `api` combinado para este grupo.

### `GET /products`

```json
[
  { "id": 1, "name": "Teclado", "stock": 10 }
]
```

### `POST /products`

```json
{ "name": "Webcam", "stock": 5 }
```

Retorna o produto com `id` e status `201`.

### `POST /products/{id}/entries`

```json
{ "quantity": 3 }
```

Adiciona unidades ao estoque e retorna o produto atualizado.

### `POST /products/{id}/withdrawals`

```json
{ "quantity": 2 }
```

Retira unidades e retorna o produto atualizado. Estoque insuficiente retorna `409`.

## Grupo 6: Quadro de tarefas

`GET /health` deve responder com `"group": 6` e o valor de `api` combinado para este grupo.

### `GET /tasks`

Aceita `status` como filtro.

```json
[
  {
    "id": 1,
    "title": "Criar a API Flask",
    "description": "Implementar as rotas",
    "status": "todo"
  }
]
```

### `POST /tasks`

```json
{
  "title": "Publicar servidor",
  "description": "Criar o túnel HTTPS"
}
```

Retorna a tarefa com `id`, `status: "todo"` e código `201`.

### `PATCH /tasks/{id}`

```json
{ "status": "doing" }
```

Estados permitidos: `todo`, `doing` e `done`.

### `DELETE /tasks/{id}`

Exclui a tarefa e retorna `204`. Tarefa inexistente retorna `404`.
