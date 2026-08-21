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
- rode localmente e depois seja publicada em uma URL pública.

Cada grupo deve seguir **apenas o contrato do seu próprio grupo**, na seção
correspondente mais abaixo: não é necessário, nem justo, olhar a
implementação dos outros grupos.

## Preparando o ambiente

O repositório já traz um `requirements.txt` com tudo que você precisa
(Flask, flask-cors e requests). A partir da raiz do repositório:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux, macOS ou WSL:

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

Dê uma olhada em `exemplo/app.py` e `exemplo/main.py` para ver uma API
Flask mínima funcionando e sendo testada com `requests`.

## Como a dinâmica funciona

1. Cada grupo implementa a API em um único arquivo Python, seguindo o
   contrato do seu grupo, com os dados em memória. Teste localmente antes
   de publicar (por exemplo, com a biblioteca `requests`). Habilite o CORS
   para o painel conseguir chamar sua API pelo navegador:

   ```python
   from flask import Flask
   from flask_cors import CORS

   app = Flask(__name__)
   CORS(app)
   ```

2. Publique a porta local em uma URL pública: na mesma rede do painel, ou
   com algum serviço de túnel/DNS (pesquise as opções disponíveis). Se o
   painel estiver em outra máquina na mesma rede, rode sua API com
   `host='0.0.0.0'` (e não apenas `port=...`) para que ela aceite conexões
   vindas de outros computadores, não só do `localhost`:

   ```python
   app.run(host='0.0.0.0', port=5001)
   ```

   Pode ser necessário também liberar a porta no firewall da máquina que
   está rodando a API.
3. Salve essa URL na página `/config` do painel. É a URL base da sua API
   (por exemplo `https://grupo1.exemplo.com`), sem nenhum caminho como
   `/products` ou `/health` no final:

   ![Página /config, com um campo de URL por grupo](docs/img/pagina-config.png)

4. O professor abre o widget do seu grupo no painel, projetado para a
   turma, e usa a miniaplicação normalmente:

   ![Painel principal com o widget da Loja virtual conectado](docs/img/painel-principal.png)

5. Qualquer erro de integração (rota errada, campo faltando, status
   incorreto, CORS bloqueado) aparece na hora na área "Última requisição"
   do painel: é assim que o contrato é validado na prática.

## Regras gerais (valem para todos os grupos)

Todas as APIs devem:

- receber e devolver JSON;
- permitir CORS para a origem do painel (use `flask-cors`);
- manter os dados em memória: não é necessário banco de dados nem
  persistência em arquivo;
- começar já com alguns dados de exemplo (mock) cadastrados em memória
  (uns 3 a 5 registros), seguindo o formato definido em "Campos dos
  objetos" do seu contrato. Sem isso, o widget aparece vazio assim que o
  professor conecta a API, antes de qualquer aluno interagir com ela;
- usar os nomes de campos **exatamente** como especificados no contrato do
  grupo (maiúsculas/minúsculas incluídas);
- usar os códigos de status HTTP indicados em cada rota. Quando uma rota
  não tiver um status de sucesso explícito no contrato, use `200` (ou
  `201` ao criar um recurso novo, `204` ao remover algo sem devolver
  corpo: uma resposta `204` não tem corpo, mesmo a API "devolvendo JSON"
  nas demais rotas);
- retornar `404` ao referenciar pelo id um recurso que não existe, e
  `400` quando faltar um campo obrigatório, o tipo estiver errado, ou o
  valor estiver fora do conjunto permitido (por exemplo um `status` que
  não é um dos estados listados no contrato). Toda quantidade recebida
  deve ser um número inteiro maior que zero, senão também é `400`;
- em respostas de erro, é opcional (mas recomendado) incluir
  `{ "error": "mensagem" }` no corpo: o painel exibe essa mensagem quando
  presente, e cai para uma mensagem genérica quando não houver;
- implementar `GET /health`, respondendo:

  ```json
  {
    "status": "ok",
    "group": 1,
    "api": "store"
  }
  ```

  Troque `group` pelo número do seu grupo e `api` pelo nome definido no
  contrato do seu grupo (indicado em cada contrato abaixo).

## Critério de sucesso

No fim da aula, o widget do seu grupo no painel deve funcionar de ponta a
ponta: listar dados, criar registros, atualizar status e tratar os erros
esperados (`400`, `404`, `409`, conforme o contrato) sem quebrar a
interface nem precisar de nenhum ajuste no frontend.

<details>
<summary><strong>Grupo 1: Loja virtual</strong></summary>

Uma lojinha simples: lista os produtos disponíveis e mantém um carrinho de
compras. O widget deixa adicionar produtos ao carrinho, ver o total,
remover um item ou esvaziar o carrinho inteiro.

![Widget do Grupo 1 (Loja virtual) no painel](docs/img/grupo-1-loja.png)

`GET /health` deve responder com `"group": 1` e `"api": "store"`.

**Campos dos objetos**

`Product`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `id` | número inteiro | gerado pela API |
| `name` | texto | |
| `price` | número decimal | |
| `stock` | número inteiro | |

`Cart`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `items` | lista de `CartItem` | |
| `total_items` | número inteiro | soma das quantidades |
| `total_price` | número decimal | soma dos `subtotal` |

`CartItem`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `product_id` | número inteiro | id do `Product` |
| `name` | texto | copiado do `Product` |
| `quantity` | número inteiro | |
| `unit_price` | número decimal | copiado do `Product.price` |
| `subtotal` | número decimal | `unit_price * quantity` |

### `GET /products`

Exemplo: `GET /products`. Retorna `200` com uma lista:

```json
[
  { "id": 1, "name": "Fone de Ouvido", "price": 129.90, "stock": 8 }
]
```

### `GET /cart`

Exemplo: `GET /cart`.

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

Exemplo: `POST /cart/items`. Entrada:

```json
{ "product_id": 1, "quantity": 2 }
```

Retorna o carrinho atualizado com `201`. Produto inexistente retorna `404`; quantidade inválida retorna `400`; estoque insuficiente retorna `409`.

Se o produto já estiver no carrinho, some a `quantity` no mesmo `CartItem`
em vez de criar um item duplicado (a verificação de estoque insuficiente
considera a quantidade total resultante, incluindo o que já está no
carrinho). O campo `stock` do `Product` não muda quando um item é
adicionado ao carrinho: ele só representa o limite disponível.

### `DELETE /cart/items/{product_id}`

Exemplo: `DELETE /cart/items/1` (remove o produto de id `1` do carrinho).
Retorna o carrinho atualizado com `200`. Item inexistente retorna `404`.

### `DELETE /cart`

Exemplo: `DELETE /cart`. Esvazia o carrinho e retorna sua representação
vazia com `200`.

</details>

<details>
<summary><strong>Grupo 2: Restaurante</strong></summary>

Um sistema de pedidos de restaurante: lista o cardápio e permite criar um
pedido vinculado a uma mesa. O widget também acompanha os pedidos abertos
e deixa avançar o status de preparo de cada um.

![Widget do Grupo 2 (Restaurante) no painel](docs/img/grupo-2-restaurante.png)

`GET /health` deve responder com `"group": 2` e `"api": "restaurant"`.

**Campos dos objetos**

`MenuItem`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `id` | número inteiro | gerado pela API |
| `name` | texto | |
| `price` | número decimal | |
| `category` | texto | |

`Order`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `id` | número inteiro | gerado pela API |
| `table` | número inteiro | |
| `items` | lista de `OrderItem` | |
| `total` | número decimal | soma dos `subtotal` |
| `status` | texto | `received`, `preparing`, `ready` ou `delivered` |

`OrderItem`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `menu_item_id` | número inteiro | id do `MenuItem` |
| `name` | texto | copiado do `MenuItem` |
| `quantity` | número inteiro | |
| `unit_price` | número decimal | copiado do `MenuItem.price` |
| `subtotal` | número decimal | `unit_price * quantity` |

### `GET /menu`

Exemplo: `GET /menu`.

```json
[
  { "id": 1, "name": "Hambúrguer", "price": 28.00, "category": "Pratos" }
]
```

### `GET /orders`

Exemplo: `GET /orders`. Retorna `200` com uma lista, no mesmo formato da
resposta do `POST /orders`:

```json
[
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
]
```

### `POST /orders`

Exemplo: `POST /orders`. Entrada:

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

Exemplo: `PATCH /orders/1/status` (atualiza o pedido de id `1`). Entrada:

```json
{ "status": "preparing" }
```

Estados, em ordem: `received`, `preparing`, `ready` e `delivered`. É
permitido avançar direto para qualquer estado à frente do atual, inclusive
pulando estados intermediários (o painel permite isso), mas não voltar
para um estado anterior; tentar voltar retorna `409`.

</details>

<details>
<summary><strong>Grupo 3: Agenda</strong></summary>

Uma agenda de consultas: mostra os horários disponíveis por profissional e
data, permite marcar uma consulta para um paciente e cancelar consultas já
marcadas.

![Widget do Grupo 3 (Agenda) no painel](docs/img/grupo-3-agenda.png)

`GET /health` deve responder com `"group": 3` e `"api": "agenda"`.

**Campos dos objetos**

`Slot`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `date` | texto | formato `AAAA-MM-DD` |
| `time` | texto | formato `HH:MM` |
| `professional` | texto | |
| `available` | booleano | |

`Appointment`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `id` | número inteiro | gerado pela API |
| `professional` | texto | |
| `date` | texto | formato `AAAA-MM-DD` |
| `time` | texto | formato `HH:MM` |
| `patient` | texto | |

### `GET /slots`

Aceita `date` e `professional` como query parameters. Exemplo:
`GET /slots?date=2026-08-25&professional=Dra. Ana`.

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

`Slot` e `Appointment` são independentes: criar um agendamento não exige
que o horário exista antes em `/slots`, e o painel não usa `/slots` para
montar o formulário. O único conflito que importa para o contrato é entre
`Appointment`s: duas consultas iguais em `professional` + `date` + `time`.

### `GET /appointments`

Exemplo: `GET /appointments`. Retorna `200` com uma lista:

```json
[
  {
    "id": 1,
    "professional": "Dra. Ana",
    "date": "2026-08-25",
    "time": "14:00",
    "patient": "Carlos"
  }
]
```

### `POST /appointments`

Exemplo: `POST /appointments`. Entrada:

```json
{
  "professional": "Dra. Ana",
  "date": "2026-08-25",
  "time": "14:00",
  "patient": "Carlos"
}
```

Resposta `201`, com os mesmos campos da entrada mais o `id`:

```json
{
  "id": 1,
  "professional": "Dra. Ana",
  "date": "2026-08-25",
  "time": "14:00",
  "patient": "Carlos"
}
```

Horário ocupado retorna `409`.

### `DELETE /appointments/{id}`

Exemplo: `DELETE /appointments/1` (cancela o agendamento de id `1`).
Retorna `204`. Agendamento inexistente retorna `404`.

</details>

<details>
<summary><strong>Grupo 4: Biblioteca</strong></summary>

Um sistema de biblioteca: lista o catálogo de livros com a disponibilidade
de cada um, permite emprestar um livro disponível para um usuário e
devolvê-lo depois.

![Widget do Grupo 4 (Biblioteca) no painel](docs/img/grupo-4-biblioteca.png)

`GET /health` deve responder com `"group": 4` e `"api": "library"`.

**Campos dos objetos**

`Book`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `id` | número inteiro | gerado pela API |
| `title` | texto | |
| `author` | texto | |
| `available` | booleano | `false` enquanto estiver emprestado |

`Loan`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `book_id` | número inteiro | id do `Book` |
| `title` | texto | copiado do `Book` |
| `user` | texto | quem pegou o livro emprestado |

### `GET /books`

Aceita `q` para pesquisar por título ou autor. Exemplo: `GET /books?q=clean`.

```json
[
  { "id": 1, "title": "Clean Code", "author": "Robert C. Martin", "available": true }
]
```

### `GET /loans`

Exemplo: `GET /loans`. Retorna `200` com os empréstimos ativos:

```json
[
  { "book_id": 1, "title": "Clean Code", "user": "João" }
]
```

### `POST /loans`

Exemplo: `POST /loans`.

```json
{ "book_id": 1, "user": "João" }
```

Retorna `201`. Livro indisponível retorna `409`.

### `POST /returns`

Exemplo: `POST /returns`.

```json
{ "book_id": 1 }
```

Remove o empréstimo e torna o livro disponível. Empréstimo inexistente retorna `404`.

</details>

<details>
<summary><strong>Grupo 5: Estoque</strong></summary>

Um controle de estoque: lista os produtos cadastrados com a quantidade
disponível, permite cadastrar um produto novo e registrar entradas ou
retiradas de unidades.

![Widget do Grupo 5 (Estoque) no painel](docs/img/grupo-5-estoque.png)

`GET /health` deve responder com `"group": 5` e `"api": "inventory"`.

**Campos dos objetos**

`Product`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `id` | número inteiro | gerado pela API |
| `name` | texto | |
| `stock` | número inteiro | |

### `GET /products`

Exemplo: `GET /products`.

```json
[
  { "id": 1, "name": "Teclado", "stock": 10 }
]
```

### `POST /products`

Exemplo: `POST /products`.

```json
{ "name": "Webcam", "stock": 5 }
```

Retorna o produto com `id` e status `201`.

### `POST /products/{id}/entries`

Exemplo: `POST /products/1/entries` (adiciona ao produto de id `1`).

```json
{ "quantity": 3 }
```

Adiciona unidades ao estoque e retorna o produto atualizado.

### `POST /products/{id}/withdrawals`

Exemplo: `POST /products/1/withdrawals` (retira do produto de id `1`).

```json
{ "quantity": 2 }
```

Retira unidades e retorna o produto atualizado. Estoque insuficiente retorna `409`.

</details>

<details>
<summary><strong>Grupo 6: Quadro de tarefas</strong></summary>

Um quadro Kanban de tarefas: lista as tarefas organizadas em três colunas
(a fazer, em andamento, concluída), permite criar uma tarefa nova, mover
entre colunas e excluir.

![Widget do Grupo 6 (Tarefas) no painel](docs/img/grupo-6-tarefas.png)

`GET /health` deve responder com `"group": 6` e `"api": "tasks"`.

**Campos dos objetos**

`Task`:

| Campo | Tipo | Observações |
| --- | --- | --- |
| `id` | número inteiro | gerado pela API |
| `title` | texto | |
| `description` | texto | |
| `status` | texto | `todo`, `doing` ou `done` |

### `GET /tasks`

Aceita `status` como filtro. Exemplo: `GET /tasks?status=doing`.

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

Exemplo: `POST /tasks`.

```json
{
  "title": "Publicar servidor",
  "description": "Publicar a API em uma URL pública"
}
```

Retorna a tarefa com `id`, `status: "todo"` e código `201`.

### `PATCH /tasks/{id}`

Exemplo: `PATCH /tasks/1` (atualiza a tarefa de id `1`).

```json
{ "status": "doing" }
```

Estados permitidos: `todo`, `doing` e `done`.

### `DELETE /tasks/{id}`

Exemplo: `DELETE /tasks/1` (exclui a tarefa de id `1`). Retorna `204`.
Tarefa inexistente retorna `404`.

</details>
