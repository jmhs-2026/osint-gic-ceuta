# Guarda cifrado el token de GitHub con el que la web «Datos básicos» envía pedidos a la cola privada.
# Lo ejecuta la persona dueña del token (nunca Claude):   python guardar_token.py
# El token debe ser «fine-grained», con acceso SOLO al repositorio de la cola y permiso Contents: Read and write.
# Se cifra con la clave pública de la app (data.json): solo quien entra con el código puede usarlo.
import os,sys,json,base64,getpass,urllib.request,urllib.error
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
COLA="jmhs-2026/datos-cola"
R=os.path.dirname(os.path.abspath(__file__))
e64=lambda b:base64.b64encode(b).decode()
tok=getpass.getpass("Pega el token de GitHub (no se verá al pegarlo) y pulsa Intro: ").strip()
if not tok.startswith("github_pat_"): sys.exit("Eso no parece un token fine-grained (empieza por github_pat_). No se ha guardado nada.")
req=urllib.request.Request("https://api.github.com/repos/"+COLA,headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","User-Agent":"datos-basicos"})
try: info=json.load(urllib.request.urlopen(req,timeout=20))
except urllib.error.HTTPError as e: sys.exit("GitHub rechaza el token (%d): revisa que tenga acceso al repositorio %s. No se ha guardado nada."%(e.code,COLA))
if not info.get("private"): sys.exit("El repositorio "+COLA+" tiene que ser privado. No se ha guardado nada.")
D=json.load(open(os.path.join(R,"data.json"),encoding="utf-8"))
pub=serialization.load_der_public_key(base64.b64decode(D["pub"]))
k=AESGCM.generate_key(256);iv=os.urandom(12)
ek=pub.encrypt(k,padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
json.dump({"v":1,"cola":COLA,"tok":{"ek":e64(ek),"iv":e64(iv),"ct":e64(AESGCM(k).encrypt(iv,tok.encode(),None))}},
          open(os.path.join(R,"datos","token.json"),"w",encoding="utf-8"))
print("OK: token comprobado y guardado cifrado en datos\\token.json")
