#!/usr/bin/env python3
"""Genera el informe Word (plantilla permanente OSINT CEUTA) a partir del informe.json de un barrido.
Uso: python3 osint_informe_docx.py informe.json salida.docx [--apartado "Inmigración"] [--previo previo.json]
informe.json: el mismo que se publica en la app (imagenes con "ruta" local). Claves opcionales extra:
  "valoracion":[{"titulo":"Novedades del periodo:","texto":"..."}], "periodo":"07/12 22:39 → 08/12 08:57".
No lee ni escribe nada en la nube. Requiere: pip install --break-system-packages python-docx pillow"""
import sys,json,re,datetime,os
from zoneinfo import ZoneInfo
from PIL import Image as PI
from docx import Document
from docx.shared import Pt,Mm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
a=sys.argv[1:];src,out=a[0],a[1];ap="";prv=None
if "--apartado" in a:ap=a[a.index("--apartado")+1]
if "--previo" in a:prv=json.load(open(a[a.index("--previo")+1],encoding="utf-8"))
r=json.load(open(src,encoding="utf-8"))
NAVY='12284C';GREEN='2E8B57';AMB='D9922B';BLUE='2D6CDF';RED='C0392B';LIGHT='EEF2F8';GREY='5B6573'
TAG={'V':('INFORMACIÓN CONSTATADA',GREEN),'A':('NO VERIFICADO',AMB),'B':('ANTECEDENTE',BLUE),'R':('ALERTA',RED)}
NIV={'sin-novedad':('SIN NOVEDAD',GREEN),'atencion':('ATENCIÓN',AMB),'alerta':('ALERTA',RED)}
now=datetime.datetime.now(ZoneInfo("Europe/Madrid"));fecha=now.strftime("%d/%m/%Y · %H:%M")
d=Document();s=d.sections[0];s.page_width=Mm(210);s.page_height=Mm(297)
s.left_margin=s.right_margin=Mm(18);s.top_margin=Mm(24);s.bottom_margin=Mm(16);s.header_distance=Mm(6);s.footer_distance=Mm(7)
st=d.styles['Normal'];st.font.name='Calibri';st.font.size=Pt(10);st.element.rPr.rFonts.set(qn('w:eastAsia'),'Calibri');st.paragraph_format.space_after=Pt(3)
def shade(c,h):
    pr=c._tc.get_or_add_tcPr();e=OxmlElement('w:shd');e.set(qn('w:val'),'clear');e.set(qn('w:color'),'auto');e.set(qn('w:fill'),h);pr.append(e)
def borders(t,col='C9D1DE',sz=4,none=False):
    pr=t._tbl.tblPr
    for o in pr.findall(qn('w:tblBorders')):pr.remove(o)
    bd=OxmlElement('w:tblBorders')
    for e in('top','left','bottom','right','insideH','insideV'):
        el=OxmlElement('w:'+e);el.set(qn('w:val'),'nil' if none else 'single')
        if not none:el.set(qn('w:sz'),str(sz));el.set(qn('w:color'),col)
        bd.append(el)
    pr.append(bd)
def widths(t,ws):
    t.autofit=False;pr=t._tbl.tblPr
    for tag in('tblW','tblLayout'):
        for o in pr.findall(qn('w:'+tag)):pr.remove(o)
    w=OxmlElement('w:tblW');w.set(qn('w:w'),str(int(sum(ws)*56.7)));w.set(qn('w:type'),'dxa');pr.append(w)
    l=OxmlElement('w:tblLayout');l.set(qn('w:type'),'fixed');pr.append(l)
    for g,x in zip(t._tbl.tblGrid.findall(qn('w:gridCol')),ws):g.set(qn('w:w'),str(int(x*56.7)))
    for row in t.rows:
        for c,x in zip(row.cells,ws):c.width=Mm(x)
NAV=re.compile(r'(?<![\w])(navidad(?:es)?|nochebuena|nochevieja|a[ñn]o nuevo|fiestas navide[ñn]as|reyes magos|(?:2[2-9]|3[01])/12(?:/20\d\d)?|0?[1-6]/0?1(?:/20\d\d)?|20\d\d/12/(?:2[2-9]|3[01])|20\d\d/0?1/0?[1-6]|(?:2[2-9]|3[01])(?: y (?:2[2-9]|3[01]))? de diciembre|[1-6](?: y [1-6])? de enero)(?![\w])',re.I)
def _run1(p,t,b,sz,col,it):
    x=p.add_run(t);x.bold=b;x.italic=it
    if sz:x.font.size=Pt(sz)
    if col:x.font.color.rgb=RGBColor.from_string(col)
    return x
def run(p,t,b=False,sz=None,col=None,it=False):
    if not t or col=='FFFFFF' or not NAV.search(t):return _run1(p,t,b,sz,col,it)
    i=0;x=None
    for m in NAV.finditer(t):
        if m.start()>i:x=_run1(p,t[i:m.start()],b,sz,col,it)
        x=_run1(p,m.group(0).upper(),True,sz,'C00000',it);i=m.end()
    if i<len(t):x=_run1(p,t[i:],b,sz,col,it)
    return x
def link(p,u,t=None):
    if not re.match(r'https?://',u or ''):run(p,u or '');return
    rid=p.part.relate_to(u,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
    h=OxmlElement('w:hyperlink');h.set(qn('r:id'),rid);rr=OxmlElement('w:r');pr=OxmlElement('w:rPr')
    for tag,val in(('color',BLUE),('u','single'),('sz','17')):
        e=OxmlElement('w:'+tag);e.set(qn('w:val'),val);pr.append(e)
    rr.append(pr);tx=OxmlElement('w:t');tx.text=t or u;rr.append(tx);h.append(rr);p._p.append(h)
def cp(c,t='',b=False,sz=8.5,col=None,first=True):
    p=c.paragraphs[0] if first else c.add_paragraph();p.paragraph_format.space_after=Pt(1)
    if t:run(p,t,b,sz,col)
    return p
def gap(n=2):
    p=d.add_paragraph();p.paragraph_format.space_after=Pt(0);p.paragraph_format.line_spacing=Pt(n+4)
def band(t):
    m=re.match(r'(\d)\. (.*)',t);tb=d.add_table(rows=1,cols=2);widths(tb,[12,162]);borders(tb,none=True)
    x,c=tb.rows[0].cells;shade(x,AMB);shade(c,NAVY)
    p1=cp(x,m.group(1) if m else '►',True,16,'FFFFFF');p1.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p2=cp(c,m.group(2) if m else t,True,12.5,'FFFFFF')
    for p in(p1,p2):p.paragraph_format.space_before=Pt(4);p.paragraph_format.space_after=Pt(4)
    gap()
def tagrun(p,k):
    x=run(p,' '+TAG[k][0]+' ',True,7,'FFFFFF');e=OxmlElement('w:shd');e.set(qn('w:val'),'clear');e.set(qn('w:color'),'auto');e.set(qn('w:fill'),TAG[k][1]);x._r.get_or_add_rPr().append(e)
def bullet(t,lead=None):
    p=d.add_paragraph(style='List Bullet');p.paragraph_format.space_after=Pt(2)
    if lead:run(p,lead+' ',True)
    run(p,t)
def h2(t):
    p=d.add_paragraph();p.paragraph_format.space_before=Pt(6);run(p,t,True,11,NAVY)
tmp=[]
def img(m,mw,mh):
    f=m.get('ruta','')
    if not os.path.isfile(f):return None
    im=PI.open(f).convert('RGB');w,h=im.size;sc=min(mw/w,mh/h);fn='/tmp/_inf_%d.jpg'%len(tmp);im.thumbnail((1400,1400));im.save(fn,quality=88);tmp.append(fn);return fn,w*sc,h*sc
I=r.get('interes') or [];E=r.get('entorno') or [];G=r.get('grupos') or [];F=r.get('fuentes') or []
titulo=re.sub(r'\s*\(\d{1,2}/\d{1,2},?\s*\d{1,2}:\d{2}\)','',r.get('titulo','INFORME DE SEGUIMIENTO'))
nivel=NIV.get(r.get('nivel'),('SIN DATOS',GREY))
# cabecera/pie
hp=s.header.paragraphs[0];run(hp,'OSINT CEUTA · '+(ap.upper() or 'SEGUIMIENTO'),True,10,NAVY);run(hp,'\t\tBarrido '+fecha,False,8,GREY)
pb=OxmlElement('w:pBdr');bt=OxmlElement('w:bottom');bt.set(qn('w:val'),'single');bt.set(qn('w:sz'),'12');bt.set(qn('w:color'),AMB);pb.append(bt);hp._p.get_or_add_pPr().append(pb)
fp=s.footer.paragraphs[0];run(fp,'INFORMACIÓN RESERVADA · Solo lectura, no divulgar    Página ',False,7.5,GREY)
for typ,tx in(('begin',None),(None,'PAGE'),('end',None)):
    x=fp.add_run();x.font.size=Pt(7.5)
    if typ:f=OxmlElement('w:fldChar');f.set(qn('w:fldCharType'),typ);x._r.append(f)
    else:i=OxmlElement('w:instrText');i.set(qn('xml:space'),'preserve');i.text=tx;x._r.append(i)
# portada
tb=d.add_table(rows=1,cols=2);widths(tb,[124,50]);borders(tb,none=True);L,R=tb.rows[0].cells;shade(L,NAVY);shade(R,nivel[1])
p=cp(L,'OSINT CEUTA  ·  '+(ap.upper() or 'SEGUIMIENTO'),True,8.5,'F5C26B');p.paragraph_format.space_before=Pt(8)
p=cp(L,'',first=False);run(p,titulo.capitalize() if titulo.isupper() else titulo,True,20,'FFFFFF');p.paragraph_format.space_after=Pt(4)
p=cp(L,'',first=False);run(p,'Último barrido: ',False,9.5,'C9D6EE');run(p,fecha,True,9.5,'FFFFFF');p.paragraph_format.space_after=Pt(0)
p=cp(L,'',first=False);run(p,'Periodo analizado: ',False,9.5,'C9D6EE');run(p,r.get('periodo','desde el barrido anterior'),True,9.5,'FFFFFF');p.paragraph_format.space_after=Pt(8)
p=cp(R,'NIVEL DEL BARRIDO',True,8,'FFFFFF');p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_before=Pt(14)
p=cp(R,'',first=False);run(p,nivel[0],True,20,'FFFFFF');p.alignment=WD_ALIGN_PARAGRAPH.CENTER
gap()
# bloque 1
band('1. RESUMEN EJECUTIVO Y SITUACIÓN ACTUAL')
nimg=sum(len(x.get('imagenes') or []) for x in I);nver=sum(1 for x in I if x.get('verificado'))
msgs=sum(len(g.get('mensajes',[])) for g in G)
c1=[('NIVEL',nivel[0],nivel[1],'del barrido'),('PUBLICACIONES DE INTERÉS',str(len(I)),AMB if I else GREEN,'%d constatadas · %d no verificadas'%(nver,len(I)-nver)),
 ('WHATSAPP' if G else 'ENTORNO',(str(len(G))+' grupos') if G else str(len(E)),NAVY,('%d mensajes'%msgs) if G else 'puntos de contexto'),('IMÁGENES / CAPTURAS',str(nimg),NAVY,'originales incluidas')]
tb=d.add_table(rows=3,cols=4);widths(tb,[43.5]*4);borders(tb,none=True)
for j,(t,v,col,sb) in enumerate(c1):
    a0,a1,a2=[tb.rows[k].cells[j] for k in range(3)];shade(a0,col);shade(a1,LIGHT);shade(a2,LIGHT)
    cp(a0,t,True,7.5,'FFFFFF');p=cp(a1,v,True,19 if len(v)<9 else 14,col);p.paragraph_format.space_before=Pt(3);cp(a2,sb,False,7.5,GREY)
gap(4);h2('Estado y principales novedades')
est=r.get('estado') or ['Sin datos.']
tb=d.add_table(rows=len(est),cols=2);widths(tb,[6,168]);borders(tb,'D5DBE6',4)
for row,t in zip(tb.rows,est):
    shade(row.cells[0],nivel[1]);cp(row.cells[0],'');cp(row.cells[1],t,False,9)
for n in (r.get('notas') or [])[:0]:pass
gap(4);tb=d.add_table(rows=2,cols=4);widths(tb,[43.5]*4);borders(tb,none=True)
for j,(k,t) in enumerate(zip('VABR',['Observado directamente en la fuente. No implica que lo afirmado sea cierto.','Afirmación de terceros sin corroboración independiente.','Procede de barridos anteriores.','Solo con hecho concreto acreditado.'])):
    tagrun(tb.rows[0].cells[j].paragraphs[0],k);cp(tb.rows[1].cells[j],t,False,7.5,GREY)
d.add_page_break()
# bloque 2
band('2. PUNTOS DE INTERÉS DESTACADOS')
if I:
    tb=d.add_table(rows=1,cols=5);borders(tb)
    for c,t in zip(tb.rows[0].cells,['#','Plataforma · perfil','Fecha','Contenido y motivo de interés','Estado']):shade(c,NAVY);cp(c,t,True,8.5,'FFFFFF')
    for i,x in enumerate(I):
        cs=tb.add_row().cells;v=x.get('verificado');shade(cs[0],GREEN if v else AMB);cp(cs[0],str(i+1),True,9,'FFFFFF');cp(cs[1],x.get('medio',''),True);cp(cs[2],x.get('fecha',''))
        t=x.get('texto','');cp(cs[3],t[:420]+('…' if len(t)>420 else ''));cp(cs[4],'Constatado' if v else 'No verificado',True,8.5,GREEN if v else AMB)
    widths(tb,[7,34,17,90,26])
    p=d.add_paragraph();run(p,'No se ha usado el número de visualizaciones o reacciones para decidir la relevancia.',False,8,GREY)
else:
    p=d.add_paragraph();run(p,'Sin publicaciones de interés en este barrido.')
d.add_page_break()
# bloque 3 fichas
band('3. FICHAS DE PUBLICACIONES Y CAPTURAS ORIGINALES')
for n,x in enumerate(I,1):
    k='V' if x.get('verificado') else 'A';tb=d.add_table(rows=1,cols=2);widths(tb,[140,34]);borders(tb,none=True)
    for c in tb.rows[0].cells:shade(c,TAG[k][1])
    cp(tb.rows[0].cells[0],'FICHA %d  ·  %s'%(n,x.get('medio','')),True,9.5,'FFFFFF');p=cp(tb.rows[0].cells[1],TAG[k][0],True,7.5,'FFFFFF');p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    rows=[('Plataforma / perfil',x.get('medio','')),('Fecha',x.get('fecha','')),('Enlace',('L',x.get('url',''))),('Contenido y traducción',x.get('texto','')),('Estado','Constatado en la fuente (no implica que lo afirmado sea cierto)' if x.get('verificado') else 'No verificado: lo afirma la fuente, sin corroboración independiente')]
    rows=[q for q in rows if q[1] and q[1]!=('L','')]
    gap(0)
    inner=d.add_table(rows=len(rows),cols=2);borders(inner,'DDE3EC',2)
    for row,(kk,vv) in zip(inner.rows,rows):
        cp(row.cells[0],kk,True,8.5);p=cp(row.cells[1],'')
        if isinstance(vv,tuple):link(p,vv[1])
        else:run(p,vv,False,8.5)
    widths(inner,[30,144])
    gap(0)
    ims=[q for q in (img(m,44,70) for m in (x.get('imagenes') or [])[:4]) if q]
    if ims:
        it=d.add_table(rows=2,cols=len(ims));borders(it,none=True);widths(it,[46]*len(ims))
        for c,(fn,w,h) in zip(it.rows[0].cells,ims):c.paragraphs[0].add_run().add_picture(fn,width=Mm(w),height=Mm(h))
        for c,m in zip(it.rows[1].cells,(x.get('imagenes') or [])):cp(c,m.get('pie',''),False,7.5,GREY)
    else:
        p=d.add_paragraph();run(p,'No se dispone de captura original de esta publicación en el barrido.',False,8,GREY,True)
    gap(6)
ant=[e for e in E if e.get('antecedente')]
if ant:
    band('ANEXO · ANTECEDENTES')
    for e in ant:
        p=d.add_paragraph();tagrun(p,'B');run(p,'  '+(e.get('fecha','')+' · ' if e.get('fecha') else ''),True,9);run(p,e.get('texto',''),False,9)
        if e.get('url'):p2=d.add_paragraph();link(p2,e['url'])
d.add_page_break()
# bloque 4 cronología
band('4. CRONOLOGÍA DE MENSAJES Y ACTIVIDAD DETECTADA')
p=d.add_paragraph();run(p,'Fecha de publicación (la de grabación solo si consta). Una misma publicación repetida cuenta una sola vez.',False,8,GREY)
def key(e):
    m=re.search(r'(\d\d)/(\d\d)(?:\D+(\d\d):(\d\d))?',e[0]);return (int(m.group(2)),int(m.group(1)),int(m.group(3) or 0),int(m.group(4) or 0)) if m else (99,0,0,0)
ev=[]
for g in G:
    for m in g.get('mensajes',[]):
        who=m.get('nombre','')+(' (%s)'%m['telefono'] if m.get('telefono') else '');ev.append((m.get('hora',''),'WhatsApp',(g.get('nombre','')[:30]+' · '+who),m.get('contenido','')[:140],'ANTECEDENTE' if 'anterior' in g.get('nombre','').lower() else 'NUEVO'))
for x in I:ev.append((x.get('fecha',''),(x.get('medio','').split(':')[0] or 'Fuente')[:14],x.get('medio',''),x.get('texto','')[:140],'NUEVO'))
for e in E:ev.append((e.get('fecha',''),'Entorno','Entorno próximo' ,e.get('texto','')[:140],'ANTECEDENTE' if e.get('antecedente') else 'ENTORNO'))
ev.sort(key=key)
if ev:
    tb=d.add_table(rows=1,cols=5);borders(tb)
    for c,t in zip(tb.rows[0].cells,['Fecha / hora','Plataforma','Autor o grupo','Descripción','Estado']):shade(c,NAVY);cp(c,t,True,8.5,'FFFFFF')
    for e in ev:
        cs=tb.add_row().cells
        for c,t in zip(cs,e):cp(c,t,False,8)
        col={'WhatsApp':GREEN,'Facebook':BLUE,'Entorno':BLUE}.get(e[1],NAVY);shade(cs[1],col)
        for q in cs[1].paragraphs:
            for x in q.runs:x.font.color.rgb=RGBColor.from_string('FFFFFF');x.bold=True
        if len(tb.rows)%2==0:
            for c in(cs[0],cs[2],cs[3],cs[4]):shade(c,'F4F7FB')
    widths(tb,[19,17,45,76,17])
else:
    p=d.add_paragraph();run(p,'Sin actividad que registrar.')
d.add_page_break()
# bloque 5
band('5. FUENTES Y ENLACES DIRECTOS')
for f in F:
    p=d.add_paragraph(style='List Bullet');run(p,(f.get('texto','')+' — ') if f.get('texto') else '');link(p,f.get('url',''))
for iv in r.get('invitaciones') or []:
    p=d.add_paragraph(style='List Bullet');run(p,'Invitación (no abierta): ',True);link(p,iv.get('enlace',''));run(p,'  '+iv.get('grupo','')+' · '+iv.get('autor','')+' · '+iv.get('fecha',''),False,8,GREY)
gap(6)
# bloque 6
band('6. VALORACIÓN FINAL')
val=r.get('valoracion')
if val:
    for v in val:
        if isinstance(v,dict):bullet(v.get('texto',''),v.get('titulo'))
        else:bullet(str(v))
else:
    for t in (r.get('notas') or ['Sin valoración adicional.']):bullet(t)
ORD={'tcPr':['cnfStyle','tcW','gridSpan','hMerge','vMerge','tcBorders','shd','noWrap','tcMar','textDirection','tcFitText','vAlign','hideMark'],
'rPr':['rStyle','rFonts','b','bCs','i','iCs','caps','smallCaps','strike','dstrike','outline','shadow','emboss','imprint','noProof','snapToGrid','vanish','webHidden','color','spacing','w','kern','position','sz','szCs','highlight','u','effect','bdr','shd','fitText','vertAlign','rtl','cs','em','lang'],
'tblPr':['tblStyle','tblpPr','tblOverlap','bidiVisual','tblStyleRowBandSize','tblStyleColBandSize','tblW','jc','tblCellSpacing','tblInd','tblBorders','shd','tblLayout','tblCellMar','tblLook'],
'pPr':['pStyle','keepNext','keepLines','pageBreakBefore','framePr','widowControl','numPr','suppressLineNumbers','pBdr','shd','tabs','suppressAutoHyphens','spacing','ind','contextualSpacing','jc','outlineLvl','rPr','sectPr']}
def reorder(root):
    for tag,order in ORD.items():
        for el in root.iter(qn('w:'+tag)):
            kids=list(el);k2=sorted(kids,key=lambda c:order.index(c.tag.split('}')[1]) if c.tag.split('}')[1] in order else 999)
            if k2!=kids:
                for c in kids:el.remove(c)
                for c in k2:el.append(c)
z=d.settings.element.find(qn('w:zoom'))
if z is not None:z.set(qn('w:percent'),'100')
reorder(d.element);reorder(s.header._element);reorder(s.footer._element)
d.save(out)
for f in tmp:
    try:os.remove(f)
    except OSError:pass
print('OK',out)
