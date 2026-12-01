# Saca el mapa original (sin cifrar) de index.html, para poder editarlo.
# Uso: python3 herramientas/descifrar.py index.html mapa_fuente.html CLAVE
# El archivo resultante tiene los datos de los clientes: NO subirlo al repositorio (es público).
import re, base64, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src,dst,pin=sys.argv[1],sys.argv[2],sys.argv[3]
t=open(src,encoding='utf-8').read()
g=lambda k: re.search(k+r':"([^"]+)"',t).group(1)
n=int(re.search(r'n:(\d+)\}',t).group(1)); d=lambda x: base64.b64decode(x)
key=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=d(g('s')),iterations=n).derive(pin.encode())
open(dst,'wb').write(AESGCM(key).decrypt(d(g('i')),d(g('c')),None)); print('ok ->',dst)
