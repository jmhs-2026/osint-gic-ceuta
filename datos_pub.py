# Cifra los enlaces de la página «Datos básicos» con la clave pública de la app OSINT.
# Uso: python3 datos_pub.py data.json enlaces.json datos/datos.json
# enlaces.json (NO subir al repositorio): {"grupos":[{"titulo":..,"aviso":..,"pendiente":..,"botones":[{"icono":..,"nombre":..,"nota":..,"url":"https://..."}]}]}
import sys,os,json,base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
d64=base64.b64decode;e64=lambda b:base64.b64encode(b).decode()
D=json.load(open(sys.argv[1],encoding="utf-8"));E=json.load(open(sys.argv[2],encoding="utf-8"))
for g in E["grupos"]:
    for b in g.get("botones",[]):
        if not b["url"].startswith("https://"): sys.exit("ERROR: enlace no válido %r"%b["url"])
pub=serialization.load_der_public_key(d64(D["pub"]))
k=AESGCM.generate_key(256);iv=os.urandom(12)
ek=pub.encrypt(k,padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
out={"v":1,"wrap":D["wrap"],"enlaces":{"ek":e64(ek),"iv":e64(iv),"ct":e64(AESGCM(k).encrypt(iv,json.dumps(E,ensure_ascii=False).encode(),None))}}
json.dump(out,open(sys.argv[3],"w",encoding="utf-8"),ensure_ascii=False);print("OK",sum(len(g.get("botones",[])) for g in E["grupos"]),"botones")
