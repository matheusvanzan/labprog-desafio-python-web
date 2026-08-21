# Servidor do painel (guia do professor)

Servidor Flask que entrega o painel do professor e guarda, de forma
compartilhada, a URL pública informada por cada grupo. Este arquivo reúne
as instruções de instalação, execução e publicação do projeto inteiro
(painel + APIs de referência). O `README.md` na raiz do repositório é
apenas o enunciado do desafio entregue aos alunos.

## O que tem aqui

- `app.py`: servidor Flask. Serve `index.html`, `config.html` e os endpoints `/api/groups`.
- `index.html`: painel do professor (frontend com os seis widgets), pensado para ser projetado.
- `config.html`: página simples para os alunos configurarem a URL do próprio grupo (veja "Página de configuração para os grupos" abaixo).
- `data/groups.json`: arquivo real, atualizado pelo servidor. Contém, por
  grupo, `id`, `name` e a `url` atual.
- `requirements.txt`: dependência do servidor (apenas Flask).

## Estrutura do projeto

```text
python-web-lab/
├── server/           # servidor Flask do painel do professor (frontend + endpoints de configuração)
├── apis/             # implementações de referência das seis APIs (gitignored, não vai para os alunos)
├── exemplo/          # exemplo mínimo de API Flask + cliente requests, para mostrar em sala
└── README.md         # enunciado do desafio, entregue aos alunos
```

## Ambiente virtual único

O projeto usa um único `.venv` na raiz, compartilhado pelo painel e pelas
APIs de referência. A partir da raiz do repositório:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt -r server\requirements.txt
```

`.venv/` está no `.gitignore` e não deve ser versionado.

## Executando o painel

```powershell
.\run-server.ps1
```

Ou manualmente, sempre a partir da raiz do repositório:

```powershell
.venv\Scripts\python.exe server\app.py
```

O painel fica disponível em:

```text
http://localhost:8000
```

O caminho de `data/groups.json`, `index.html` e `config.html` é resolvido a
partir da localização de `app.py`, então o comando funciona independente do
diretório em que o terminal está.

## Página de configuração para os grupos

```text
http://localhost:8000/config
```

Página separada do painel principal, para os próprios grupos acessarem e
salvarem a URL da sua API — sem precisar montar a requisição `PUT` na mão
nem ver o painel completo do professor. O aluno escolhe o grupo em um
seletor, cola a URL e clica em "Salvar URL" (ou "Remover URL" para
limpar). Ela usa os mesmos endpoints `/api/groups` descritos abaixo.

Se o painel for publicado por um túnel HTTPS, essa mesma URL pública serve
`/config` — basta trocar a porta 8000 pela URL do túnel.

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

## Endpoints

```http
GET    /api/groups
PUT    /api/groups/{group_id}/url
DELETE /api/groups/{group_id}/url
```

`GET /api/groups` retorna a lista de grupos com `id`, `name` e `url`.

`PUT /api/groups/{group_id}/url` espera o corpo:

```json
{ "url": "https://api-do-grupo.trycloudflare.com" }
```

Retorna `200` com o grupo atualizado, `400` se faltar `url` e `404` se o
grupo não existir. Não há autenticação: qualquer grupo pode salvar a URL
de qualquer widget — a expectativa é que cada grupo mexa só no seu.

`DELETE /api/groups/{group_id}/url` limpa a URL salva. Retorna `200` com
o grupo atualizado, ou `404` se o grupo não existir.

## Concorrência e persistência

As escritas em `data/groups.json` são protegidas por um lock em memória e
gravadas de forma atômica (arquivo temporário + substituição), evitando
corromper o arquivo caso dois grupos salvem a URL ao mesmo tempo.

## Publicando o painel

Se o painel precisar ficar acessível fora da rede local (por exemplo, para
os grupos enviarem a URL remotamente), publique a porta 8000 com um túnel
HTTPS:

```bash
cloudflared tunnel --url http://localhost:8000
```

Como o próprio Flask serve o frontend e os endpoints de configuração no
mesmo domínio, não há problema de CORS entre eles. O CORS só é necessário
nas APIs de cada grupo (ver `apis/`), pois são chamadas diretamente pelo
navegador a partir do painel.

## Observações

- Os dados das APIs de referência são perdidos quando o servidor é reiniciado.
- Não há autenticação nem código de alteração: qualquer pessoa com acesso ao painel pode editar a URL de qualquer grupo.
- As APIs em `apis/` são implementações de referência. Para a atividade, remova ou mantenha fora do repositório entregue aos alunos os arquivos das soluções.
- As URLs configuradas no painel ficam salvas em `server/data/groups.json`, compartilhadas entre todos que acessam o painel (não é `localStorage` por navegador).
- Um painel HTTPS só pode chamar APIs publicadas por HTTPS.
