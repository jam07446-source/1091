"""Muestra los cambios que Juan hizo desde el mapa (cambios.json, cifrado con la misma clave).
Uso: python3 herramientas/cambios.py cambios.json CLAVE
"""
import sys, json, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src, pin = sys.argv[1], sys.argv[2]
D = json.load(open(src, encoding='utf-8'))
u = base64.b64decode
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=u(D['s']), iterations=D['n']).derive(pin.encode())
print(json.dumps(json.loads(AESGCM(key).decrypt(u(D['i']), u(D['c']), None)), ensure_ascii=False, indent=1))
