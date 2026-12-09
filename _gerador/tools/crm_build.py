# Gera o CRM online de clientes (criptografado) em /painel-rk-fe0e6182/
# Uso: python3 _gerador/tools/crm_build.py
# Fonte (NÃO vai pro git): /home/claude/crm-privado/clientes.json ; senha em /home/claude/crm-privado/.key
import json, os, base64, secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

PRIV = '/home/claude/crm-privado'
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'painel-rk-fe0e6182')
pw = open(os.path.join(PRIV, '.key')).read().strip().encode()
raw = open(os.path.join(PRIV, 'clientes.json'), 'rb').read()
json.loads(raw)  # valida
salt, iv = secrets.token_bytes(16), secrets.token_bytes(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=250000).derive(pw)
ct = AESGCM(key).encrypt(iv, raw, None)
b = lambda x: base64.b64encode(x).decode()
os.makedirs(OUT, exist_ok=True)
json.dump({'salt': b(salt), 'iv': b(iv), 'ct': b(ct), 'iter': 250000}, open(os.path.join(OUT, 'data.json'), 'w'))
print('ok', OUT)
