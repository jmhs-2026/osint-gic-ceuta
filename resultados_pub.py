# Añade un resultado a la sección «Resultados» de «Datos básicos» y lo cifra con la clave pública de la app OSINT.
# Uso: python resultados_pub.py data.json resultados-local.json datos/resultados.json resultado.json
#   resultados-local.json: lista en claro, en el ordenador (NO subir al repositorio).
#   resultado.json: {"tipo":"id"|"descarga","url":"https://...","datos":{"Etiqueta":"valor",...}}
#   Sin resultado.json, solo vuelve a cifrar la lista (por ejemplo, tras borrar entradas a mano).
# Se guardan como máximo MAX resultados (los más recientes).
import sys,os,json,base64,datetime
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
MAX=30
e64=lambda b:base64.b64encode(b).decode()
D=json.load(open(sys.argv[1],encoding="utf-8"))
local=sys.argv[2]
L=json.load(open(local,encoding="utf-8")) if os.path.exists(local) else []
if len(sys.argv)>4:
    R=json.load(open(sys.argv[4],encoding="utf-8"))
    if R.get("tipo") not in ("id","descarga"): sys.exit("ERROR: tipo debe ser id o descarga")
    if not str(R.get("url","")).startswith("https://"): sys.exit("ERROR: url no válida")
    R["fecha"]=datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    R["datos"]={str(k):str(v) for k,v in (R.get("datos") or {}).items() if v not in (None,"")}
    L.insert(0,R)
L=L[:MAX]
json.dump(L,open(local,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
pub=serialization.load_der_public_key(base64.b64decode(D["pub"]))
k=AESGCM.generate_key(256);iv=os.urandom(12)
ek=pub.encrypt(k,padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
out={"v":1,"res":{"ek":e64(ek),"iv":e64(iv),"ct":e64(AESGCM(k).encrypt(iv,json.dumps(L,ensure_ascii=False).encode(),None))}}
json.dump(out,open(sys.argv[3],"w",encoding="utf-8"),ensure_ascii=False);print("OK",len(L),"resultados")
