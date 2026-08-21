# Servidor do painel

Servidor Flask que entrega o painel do professor e guarda, de forma
compartilhada, a URL pública informada por cada grupo.

## O que tem aqui

- `app.py`: servidor Flask. Serve `index.html` e os endpoints `/api/groups`.
- `index.html`: painel do professor (frontend com os seis widgets).
- `data/groups.json`: arquivo real, atualizado pelo servidor. Contém, por
  grupo, `id`, `name`, `url` atual e o `code` (código secreto de alteração).
- `config/groups.example.json`: exemplo do formato usado em `data/groups.json`,
  para referência de quem for gerar novos códigos.
- `requirements.txt`: dependência do servidor (apenas Flask).

## Instalação

O painel compartilha o mesmo `.venv` das APIs de referência (veja o
`README.md` na raiz). Na raiz do repositório:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt -r server\requirements.txt
```

## Executando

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

O caminho de `data/groups.json` e de `index.html` é resolvido a partir da
localização de `app.py`, então o comando funciona independente do diretório
em que o terminal está.

## Antes da aula: definir os códigos de alteração

Cada grupo recebe um código próprio, usado para salvar ou remover a URL da
sua API pelo endpoint `/api/groups/{id}/url`. Antes da aula, edite
`data/groups.json` e troque os valores de `code` por códigos únicos
(veja o formato de referência em `config/groups.example.json`). Entregue a
cada grupo apenas o código do seu próprio grupo.

## Endpoints

```http
GET    /api/groups
PUT    /api/groups/{group_id}/url
DELETE /api/groups/{group_id}/url
```

`GET /api/groups` retorna a lista de grupos com `id`, `name` e `url`
(o `code` nunca é exposto).

`PUT /api/groups/{group_id}/url` espera o corpo:

```json
{ "url": "https://api-do-grupo.trycloudflare.com", "code": "codigo-do-grupo" }
```

Retorna `200` com o grupo atualizado, `400` se faltar `url` ou `code`,
`403` se o código não bater e `404` se o grupo não existir.

`DELETE /api/groups/{group_id}/url` espera o corpo:

```json
{ "code": "codigo-do-grupo" }
```

Limpa a URL salva. Mesmas regras de validação do `PUT`.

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
nas APIs de cada grupo (ver `apis/` e `contratos/`), pois são chamadas
diretamente pelo navegador a partir do painel.
