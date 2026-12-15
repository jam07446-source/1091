import os, base64, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
src,dst,pin=sys.argv[1],sys.argv[2],sys.argv[3]
html=open(src,'rb').read(); salt=os.urandom(16); iv=os.urandom(12); IT=310000
key=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=salt,iterations=IT).derive(pin.encode())
ct=AESGCM(key).encrypt(iv,html,None)
b=lambda x:base64.b64encode(x).decode()
page=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#123f2c"><title>Circuito 98001091</title>
<style>
:root{{color-scheme:light dark}}*{{box-sizing:border-box}}
body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#123f2c;font:16px/1.5 system-ui,-apple-system,Roboto,sans-serif;color:#10221a}}
.card{{width:min(360px,92vw);background:#fff;border-radius:18px;padding:26px 22px;box-shadow:0 10px 40px rgba(0,0,0,.35)}}
h1{{margin:0 0 4px;font-size:24px}}p{{margin:0 0 18px;color:#4a5568;font-size:15px}}
input[type=password]{{width:100%;font-size:20px;padding:12px 14px;border:2px solid #cbd5e1;border-radius:12px;outline:none}}input:focus{{border-color:#00843d}}
label{{display:flex;gap:8px;align-items:center;margin:14px 0;font-size:15px;color:#334155}}label input{{width:20px;height:20px}}
button{{width:100%;min-height:50px;border:0;border-radius:12px;background:#00843d;color:#fff;font:700 18px system-ui,sans-serif}}
#err{{color:#c0262d;font-weight:600;min-height:22px;margin-top:10px;font-size:15px}}
</style></head><body>
<form class="card" id="f" autocomplete="off"><h1>Circuito 98001091</h1><p>Ingresá la clave para abrir el mapa.</p>
<input type="password" id="pin" placeholder="Clave" autocomplete="current-password" required>
<label><input type="checkbox" id="rec" checked> Recordar en este celular</label>
<button id="go">Abrir mapa</button><div id="err"></div></form>
<script>
{{
const D={{s:"{b(salt)}",i:"{b(iv)}",c:"{b(ct)}",n:{IT}}};
const u=x=>Uint8Array.from(atob(x),c=>c.charCodeAt(0));
async function open_(pin){{
  const k0=await crypto.subtle.importKey('raw',new TextEncoder().encode(pin),'PBKDF2',false,['deriveKey']);
  const k=await crypto.subtle.deriveKey({{name:'PBKDF2',salt:u(D.s),iterations:D.n,hash:'SHA-256'}},k0,{{name:'AES-GCM',length:256}},false,['decrypt']);
  const pt=await crypto.subtle.decrypt({{name:'AES-GCM',iv:u(D.i)}},k,u(D.c));
  const html=new TextDecoder().decode(pt); try{{sessionStorage.setItem('c98_ses',pin)}}catch(e){{}} document.open(); document.write(html); document.close(); }}
const err=document.getElementById('err'), btn=document.getElementById('go');
let saved=null; try{{ saved=localStorage.getItem('c98_pin'); }}catch(e){{}}
if(!window.crypto||!crypto.subtle) err.textContent='Abrilo desde el link https para poder usarlo.';
else if(saved){{ btn.textContent='Abriendo…'; open_(saved).catch(()=>{{ try{{localStorage.removeItem('c98_pin')}}catch(e){{}} btn.textContent='Abrir mapa'; }}); }}
document.getElementById('f').addEventListener('submit',async e=>{{ e.preventDefault(); err.textContent=''; btn.textContent='Abriendo…'; btn.disabled=true;
  const pin=document.getElementById('pin').value.trim(), rec=document.getElementById('rec').checked;
  try{{ if(rec) try{{localStorage.setItem('c98_pin',pin)}}catch(e){{}}; await open_(pin); }} catch(x){{ try{{localStorage.removeItem('c98_pin')}}catch(e){{}} err.textContent='Clave incorrecta.'; btn.textContent='Abrir mapa'; btn.disabled=false; return; }}
  }});
}}
</script></body></html>'''
open(dst,'w',encoding='utf-8').write(page); print(len(page))
