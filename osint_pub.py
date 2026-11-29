import sys,os,json,base64,datetime,re,io,secrets
from zoneinfo import ZoneInfo
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
d64=base64.b64decode;e64=lambda b:base64.b64encode(b).decode()
p,sec,rep=sys.argv[1],sys.argv[2],sys.argv[3]
D=json.load(open(p,encoding="utf-8"));L=D["sections"].setdefault(sec,[])
if rep=="--last":
    print(L[0]["t"] if L else "ninguno");sys.exit()
r=json.load(open(rep,encoding="utf-8"))
# Imágenes de publicaciones: interes[i].imagenes=[{"ruta":"/ruta/local.jpg","pie":"..."}]
# El repositorio es público: cada imagen se guarda cifrada en img/<apartado>/ y su clave va dentro del informe cifrado.
base=os.path.dirname(os.path.abspath(p));nuevas={}
for x in r.get("interes") or []:
    if not isinstance(x,dict) or not x.get("imagenes"): continue
    out=[]
    for m in x["imagenes"]:
        try:
            from PIL import Image,ImageOps
        except ImportError:
            sys.exit("ERROR: falta Pillow (pip install pillow --break-system-packages)")
        if not os.path.isfile(m.get("ruta","")): sys.exit("ERROR: no existe la imagen %r; no se ha publicado nada"%m.get("ruta"))
        im=ImageOps.exif_transpose(Image.open(m["ruta"])).convert("RGB");im.thumbnail((1600,1600))
        buf=io.BytesIO();im.save(buf,"JPEG",quality=82,optimize=True)
        ik=AESGCM.generate_key(256);iiv=os.urandom(12);f="img/%s/%s.bin"%(sec,secrets.token_hex(16))
        nuevas[f]=AESGCM(ik).encrypt(iiv,buf.getvalue(),None)
        out.append({"f":f,"k":e64(ik),"iv":e64(iiv),"pie":m.get("pie",""),"w":im.width,"h":im.height})
    x["imagenes"]=out
# La hora la pone siempre el script (hora real de Madrid), no el informe
_n=datetime.datetime.now(ZoneInfo("Europe/Madrid"));_tx=_n.strftime("%d/%m, %H:%M")
r["actualizado"]=_n.isoformat(timespec="seconds");r["actualizadoTexto"]=_tx
if r.get("titulo"):
    r["titulo"]=(re.sub(r"\(\d{1,2}/\d{1,2},?\s*\d{1,2}:\d{2}\)","(%s)"%_tx,r["titulo"]) if re.search(r"\(\d{1,2}/\d{1,2},?\s*\d{1,2}:\d{2}\)",r["titulo"]) else r["titulo"]+" (%s)"%_tx)
pub=serialization.load_der_public_key(d64(D["pub"]))
k=AESGCM.generate_key(256);iv=os.urandom(12)
ek=pub.encrypt(k,padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
it={"t":r.get("actualizado",datetime.datetime.now().astimezone().isoformat()),"ek":e64(ek),"iv":e64(iv),"ct":e64(AESGCM(k).encrypt(iv,json.dumps(r,ensure_ascii=False).encode(),None))}
if nuevas: it["img"]=list(nuevas)  # solo nombres, para poder borrarlas cuando el informe salga del historial
tope=1 if sec=="novedades" else 40;todos=[it]+L
D["sections"][sec]=todos[:tope]
for f,blob in nuevas.items():
    os.makedirs(os.path.dirname(os.path.join(base,f)),exist_ok=True)
    with open(os.path.join(base,f),"wb") as o: o.write(blob)
for viejo in todos[tope:]:
    for f in viejo.get("img",[]):
        if re.fullmatch(r"img/[a-z]+/[a-f0-9]+\.bin",f) and os.path.isfile(os.path.join(base,f)): os.remove(os.path.join(base,f))
json.dump(D,open(p,"w",encoding="utf-8"),ensure_ascii=False);print("OK",sec,len(D["sections"][sec]),"informes,",len(nuevas),"imágenes")
