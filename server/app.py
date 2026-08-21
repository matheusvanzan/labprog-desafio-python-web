"""Servidor Flask do painel do professor.

Serve o frontend (`index.html`) e os endpoints de configuração das URLs
das APIs de cada grupo, persistindo tudo em `data/groups.json`.
"""

import json
import os
import tempfile
import threading
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / 'data' / 'groups.json'
INDEX_FILE = BASE_DIR / 'index.html'

app = Flask(__name__)

# Protege a leitura+escrita do groups.json contra corridas quando dois
# grupos salvam a URL ao mesmo tempo.
write_lock = threading.Lock()


def load_groups():
    with open(DATA_FILE, 'r', encoding='utf-8') as file:
        return json.load(file)


def save_groups(groups):
    """Grava o arquivo de forma atômica: escreve em um temporário e substitui."""
    fd, temp_path = tempfile.mkstemp(dir=DATA_FILE.parent, prefix='groups-', suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as file:
            json.dump(groups, file, ensure_ascii=False, indent=2)
            file.write('\n')
        os.replace(temp_path, DATA_FILE)
    except Exception:
        os.remove(temp_path)
        raise


def find_group(groups, group_id):
    return next((group for group in groups if group['id'] == group_id), None)


def public_group(group):
    """Remove o código de alteração antes de expor o grupo no /api/groups."""
    return {'id': group['id'], 'name': group['name'], 'url': group.get('url')}


@app.get('/')
def index():
    return send_from_directory(BASE_DIR, INDEX_FILE.name)


@app.get('/api/groups')
def list_groups():
    groups = load_groups()
    return jsonify([public_group(group) for group in groups])


@app.put('/api/groups/<int:group_id>/url')
def update_group_url(group_id):
    payload = request.get_json(silent=True) or {}
    url = (payload.get('url') or '').strip()
    code = (payload.get('code') or '').strip()

    if not url:
        return jsonify({'error': 'O campo "url" é obrigatório.'}), 400
    if not code:
        return jsonify({'error': 'O campo "code" é obrigatório.'}), 400

    with write_lock:
        groups = load_groups()
        group = find_group(groups, group_id)
        if group is None:
            return jsonify({'error': 'Grupo não encontrado.'}), 404
        if code != group.get('code'):
            return jsonify({'error': 'Código de alteração inválido.'}), 403

        group['url'] = url
        save_groups(groups)

    return jsonify(public_group(group)), 200


@app.delete('/api/groups/<int:group_id>/url')
def clear_group_url(group_id):
    payload = request.get_json(silent=True) or {}
    code = (payload.get('code') or '').strip()

    if not code:
        return jsonify({'error': 'O campo "code" é obrigatório.'}), 400

    with write_lock:
        groups = load_groups()
        group = find_group(groups, group_id)
        if group is None:
            return jsonify({'error': 'Grupo não encontrado.'}), 404
        if code != group.get('code'):
            return jsonify({'error': 'Código de alteração inválido.'}), 403

        group['url'] = None
        save_groups(groups)

    return jsonify(public_group(group)), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
