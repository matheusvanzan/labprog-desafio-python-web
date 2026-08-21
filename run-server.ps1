# Inicia o servidor do painel (server/app.py) usando o venv unico do projeto.

$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$python = Join-Path $root '.venv\Scripts\python.exe'

if (-not (Test-Path $python)) {
    Write-Error "Venv nao encontrado em $python. Crie com: python -m venv .venv ; .venv\Scripts\python.exe -m pip install -r requirements.txt -r server\requirements.txt"
    exit 1
}

& $python (Join-Path $root 'server\app.py')
