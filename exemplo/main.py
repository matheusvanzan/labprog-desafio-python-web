"""Exemplo mínimo de um cliente Python chamando a API com a biblioteca requests.

Antes de rodar este arquivo, deixe o app.py rodando em outro terminal:
    python exemplo/app.py

Depois, neste terminal:
    python exemplo/main.py
"""

import requests

BASE_URL = 'http://127.0.0.1:5000'


def main():
    print('1) GET /')
    resposta = requests.get(f'{BASE_URL}/')
    print(resposta.status_code, resposta.json())

    print('\n2) GET /soma?a=2&b=3')
    resposta = requests.get(f'{BASE_URL}/soma', params={'a': 2, 'b': 3})
    print(resposta.status_code, resposta.json())

    print('\n3) POST /saudacao')
    resposta = requests.post(f'{BASE_URL}/saudacao', json={'nome': 'Turma'})
    print(resposta.status_code, resposta.json())


if __name__ == '__main__':
    main()
