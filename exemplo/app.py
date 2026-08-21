"""Exemplo mínimo de uma API Flask, só para mostrar em sala como ela funciona.

Rode com:
    python exemplo/app.py
"""

from flask import Flask, request

app = Flask(__name__)


@app.get('/')
def ola_mundo():
    return {'mensagem': 'Olá, turma! A API está no ar.'}


@app.get('/soma')
def somar():
    a = float(request.args.get('a', 0))
    b = float(request.args.get('b', 0))
    return {'a': a, 'b': b, 'resultado': a + b}


@app.post('/saudacao')
def saudacao():
    dados = request.get_json(silent=True) or {}
    nome = dados.get('nome', 'visitante')
    return {'mensagem': f'Olá, {nome}!'}


if __name__ == '__main__':
    app.run(port=5000, debug=True)
