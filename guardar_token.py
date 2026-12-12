# Guarda cifrado el token de GitHub con el que la web «Datos básicos» envía pedidos a la cola privada.
# Lo ejecuta la persona dueña del token (nunca Claude):   python guardar_token.py
# Abre una ventanita con un campo oculto: se pega el token (Ctrl+V o clic derecho) y se pulsa «Guardar».
# El token debe ser «fine-grained», con acceso SOLO al repositorio de la cola y permiso Contents: Read and write.
# Se cifra con la clave pública de la app (data.json): solo quien entra con el código puede usarlo.
import os,json,base64,urllib.request,urllib.error,tkinter as tk
from tkinter import messagebox
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
COLA="jmhs-2026/datos-cola"
R=os.path.dirname(os.path.abspath(__file__))
e64=lambda b:base64.b64encode(b).decode()

def guardar(tok):
    tok=tok.strip()
    if not tok: return False,"El campo está vacío: no se pegó nada. Copia el token y vuelve a pegarlo con Ctrl+V."
    if not tok.startswith("github_pat_"):
        return False,"Eso no parece el token: lo pegado empieza por «%s…» y tiene %d caracteres (el token empieza por github_pat_ y tiene unos 93)."%(tok[:4],len(tok))
    req=urllib.request.Request("https://api.github.com/repos/"+COLA,headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","User-Agent":"datos-basicos"})
    try: info=json.load(urllib.request.urlopen(req,timeout=20))
    except urllib.error.HTTPError as e: return False,"GitHub rechaza el token (%d). Revisa que tenga acceso al repositorio %s."%(e.code,COLA)
    except OSError as e: return False,"No se pudo conectar con GitHub: %s"%e
    if not info.get("private"): return False,"El repositorio "+COLA+" tiene que ser privado."
    D=json.load(open(os.path.join(R,"data.json"),encoding="utf-8"))
    pub=serialization.load_der_public_key(base64.b64decode(D["pub"]))
    k=AESGCM.generate_key(256);iv=os.urandom(12)
    ek=pub.encrypt(k,padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
    json.dump({"v":1,"cola":COLA,"tok":{"ek":e64(ek),"iv":e64(iv),"ct":e64(AESGCM(k).encrypt(iv,tok.encode(),None))}},
              open(os.path.join(R,"datos","token.json"),"w",encoding="utf-8"))
    return True,"Token comprobado y guardado cifrado en datos\\token.json."

v=tk.Tk(); v.title("Guardar token de la cola"); v.attributes("-topmost",True); v.resizable(False,False)
tk.Label(v,text="Pega aquí el token de GitHub (Ctrl+V o clic derecho → Pegar).\nNo se verá: saldrán puntos.",justify="left",padx=14,pady=10).pack(anchor="w")
campo=tk.Entry(v,show="•",width=52); campo.pack(padx=14); campo.focus_force()
menu=tk.Menu(v,tearoff=0); menu.add_command(label="Pegar",command=lambda:campo.event_generate("<<Paste>>"))
campo.bind("<Button-3>",lambda e:menu.tk_popup(e.x_root,e.y_root))
def pulsar(*_):
    ok,msg=guardar(campo.get())
    if ok:
        try: v.clipboard_clear(); v.update()          # que el token no se quede en el portapapeles
        except tk.TclError: pass
        print("OK:",msg); messagebox.showinfo("Token guardado",msg,parent=v); v.destroy()
    else:
        print("ERROR:",msg); messagebox.showerror("No se ha guardado",msg,parent=v); campo.delete(0,"end"); campo.focus_force()
campo.bind("<Return>",pulsar)
tk.Button(v,text="Guardar",width=14,command=pulsar).pack(pady=12)
v.mainloop()
