"""Uso (desde PE-U2):  python datos/procesar.py [kano_original.csv]
Anonimiza, tabula y genera las tablas y graficos que main.tex incluye automaticamente."""
import csv, sys, os, re, textwrap, collections
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

PRIVADO = r"marca temporal|timestamp|correo|e-?mail|nombre|c[eé]dula|tel[eé]fono|celular|puntuaci"
OPC = ["Me gusta","Es lo que espero","Me da igual","Puedo tolerarlo","No me gusta"]
TABLA = ["QAAAO","RIIIM","RIIIM","RIIIM","RRRRQ"]   # filas: funcional; columnas: disfuncional
NOMBRES = ["Disponibilidad actualizada","Estado e historial de pagos","Recordatorios de pago",
           "Reporte y seguimiento de daños","Aviso de vencimiento de contrato","Canal propio de avisos"]

def tex(s):
    m={"\\":r"\textbackslash{}","&":r"\&","%":r"\%","$":r"\$","#":r"\#","_":r"\_","{":r"\{","}":r"\}","~":r"\textasciitilde{}","^":r"\textasciicircum{}"}
    return "".join(m.get(c,c) for c in s if ord(c)<0x250 or c in "–—“”‘’")

def leer(ruta, salida):
    with open(ruta, encoding="utf-8-sig", newline="") as f: filas=list(csv.DictReader(f))
    cols=[c for c in filas[0] if not re.search(PRIVADO,c,re.I)]
    print("Columnas eliminadas:",[c for c in filas[0] if c not in cols])
    cons=[c for c in cols if re.search(r"acepta|consent|autoriza|desea participar",c,re.I)]
    val=[r for r in filas if not any((r[c] or "").strip().lower().startswith("no") for c in cons)
         and any((r[c] or "").strip() for c in cols if c not in cons)]
    with open(salida,"w",encoding="utf-8",newline="") as f:
        w=csv.writer(f); w.writerow(["id"]+cols)
        for i,r in enumerate(val,1): w.writerow([f"R{i:02d}"]+[r[c] for c in cols])
    print(f"{salida}: {len(val)} válidas de {len(filas)}")
    return cols,val,len(filas)

def cuestionario(ruta="datos/respuestas_cuestionario.csv"):
    """Lee el CSV ya anonimizado y genera resultados/cuestionario.tex y sus graficos."""
    with open(ruta,encoding="utf-8-sig",newline="") as f: R=list(csv.DictReader(f))
    R=[r for r in R if not next(v for k,v in r.items() if k.startswith("C01")).lower().startswith("no")]
    N=len(R); col=lambda p: next(k for k in R[0] if k.startswith(p))
    EXP=[r for r in R if not r[col("C02")].startswith("No tengo")]
    def contar(p,filas,multi=True):
        d=[r[col(p)] for r in filas if r[col(p)]]
        n=collections.Counter(x for v in d for x in (set(v.split(", ")) if multi else [v]))
        return n,len(d)
    out=[f"Se recibieron {N} respuestas con consentimiento, por encima del mínimo de 15. "
         f"Solo {len(EXP)} participantes arriendan, arrendaron o buscan alojamiento; "
         f"los {N-len(EXP)} restantes declararon no tener experiencia ni estar buscando. "
         "Por ello las tablas muestran el total y, aparte, el subgrupo con experiencia. "
         "En las preguntas de selección múltiple los porcentajes pueden sumar más de 100.\n\n"]
    anexo=[]
    def tabla(titulo,p,multi=True):
        destino=out if p=='C02' else anexo
        n,m=contar(p,R,multi); e,me=contar(p,EXP,multi)
        destino.append("\\begingroup\\small\\begin{longtable}{p{8.4cm}rr}\n\\caption{"+titulo+" ("+p+")}\\\\\n"
          f"\\toprule Respuesta & Total (n={m}) & Con experiencia (n={me})\\\\\\midrule\\endhead\n")
        for o,v in sorted(n.items(),key=lambda t:(-t[1],t[0])):
            destino.append(f"{tex(o)} & {v} ({100*v/m:.0f}\\%) & {e[o]}\\\\\n")
        destino.append("\\bottomrule\\end{longtable}\\endgroup\n")
        return n
    def grafico(nombre,etq,val,xl,titulo):
        plt.figure(figsize=(7,0.42*len(val)+0.8)); y=range(len(val))[::-1]
        plt.barh(list(y),val,color="#527B68"); plt.yticks(list(y),[textwrap.fill(x,34) for x in etq],fontsize=8)
        for yy,v in zip(y,val): plt.text(v,yy,f" {v:.2f}" if isinstance(v,float) else f" {v}",va="center",fontsize=8)
        plt.xlabel(xl); plt.xlim(0,max(val)*1.12); plt.tight_layout(); plt.savefig(f"resultados/{nombre}.png",dpi=180); plt.close()
        out.append("\\begin{figure}[H]\\centering\\includegraphics[width=0.72\\linewidth]{resultados/"+nombre+".png}\\caption{"+titulo+"}\\end{figure}\n")
    for t,p,mu in [("Experiencia","C02",False),("Semestre","C03",False),("Medios de búsqueda","C04",True),
        ("Información importante al buscar","C05",True),("Nivel de dificultad, escala 1 a 5","C06",False)]: tabla(t,p,mu)
    for t,p,g in [("Dificultades de búsqueda o contratación","C07","c07"),("Dificultades con los pagos","C10","c10"),("Dificultades al solicitar reparaciones","C13","c13")]:
        n=tabla(t,p); top=sorted(n.items(),key=lambda x:(-x[1],x[0])); grafico(g,[a for a,_ in top],[b for _,b in top],"Menciones (total)",t)
    for t,p,mu in [("Medios de pago","C08",True),("Control de pagos","C09",True),("Medios de comunicación","C11",True),("Necesidad de reportar daños","C12",False)]: tabla(t,p,mu)
    etq=[];med=[]
    out.append("\\begin{table}[H]\\centering\\small\\caption{Importancia de cada aspecto, escala 1 a 4 (C14)}\\begin{tabular}{p{7cm}rrr}\\toprule Aspecto & n & Media & Valor 3 o 4\\\\\\midrule\n")
    for k in [k for k in R[0] if k.startswith("C14")]:
        a=k[k.index("[")+1:-1]; v=[int(r[k][0]) for r in R if r[k] and len(re.findall(r"\d",r[k]))==1]
        m=sum(v)/len(v); etq.append(a); med.append(m)
        out.append(f"{tex(a)} & {len(v)} & {m:.2f} & {sum(x>=3 for x in v)}\\\\\n"); print(a,len(v),round(m,2),sum(x>=3 for x in v))
    out.append("\\bottomrule\\end{tabular}\\end{table}\n")
    out.append("Las celdas vacías y las que contienen dos valores se excluyeron solo del aspecto afectado.\n")
    grafico("c14",etq,med,"Importancia media (1 a 4)","Importancia media por aspecto")
    out.append("Las tablas de frecuencia de las demás preguntas están en \\texttt{evidencias/resultados\\_cuestionario.pdf}.\n")
    open("resultados/cuestionario.tex","w",encoding="utf-8").write("".join(out))
    cab="\\documentclass[11pt,a4paper]{article}\n\\usepackage[utf8]{inputenc}\\usepackage[T1]{fontenc}\\usepackage{booktabs,longtable,lmodern}\\usepackage[margin=2.3cm]{geometry}\n\\renewcommand{\\tablename}{Tabla}\n\\begin{document}\n\\section*{Resultados del cuestionario complementario}\n"
    open("evidencias/resultados_cuestionario.tex","w",encoding="utf-8").write(cab+"".join(anexo)+"\\end{document}\n")
    for p in ["C02","C04","C05","C06","C07","C08","C09","C10","C11","C12","C13"]:
        mu=p not in("C02","C06","C12"); print(p,contar(p,R,mu),"EXP",dict(contar(p,EXP,mu)[0]))

def kano(ruta):
    cols,val,_=leer(ruta,"datos/respuestas_kano.csv")
    filas=[]
    for i,nom in enumerate(NOMBRES,1):
        cf=next(c for c in cols if c.startswith(f"F{i}-F")); cd=next(c for c in cols if c.startswith(f"F{i}-D"))
        n=collections.Counter(TABLA[OPC.index(r[cf].strip())][OPC.index(r[cd].strip())] for r in val)
        mx=max(n.values()); cat=next(x for x in "MOAIRQ" if n[x]==mx)
        base=n["A"]+n["O"]+n["M"]+n["I"]
        sp=(n["A"]+n["O"])/base if base else 0; sm=-(n["O"]+n["M"])/base if base else 0
        filas.append((f"F{i}",nom,n,cat,sp,sm))
    t=[f"Participantes válidos: {len(val)}.\n",
       "\\begin{table}[H]\\centering\\small\\caption{Clasificación Kano}\n\\begin{tabular}{llrrrrrrcrr}\\toprule\n",
       "ID & Característica & M & O & A & I & R & Q & Cat. & CS+ & CS--\\\\\\midrule\n"]
    for i,nom,n,cat,sp,sm in filas:
        t.append(f"{i} & \\parbox[t]{{4.2cm}}{{\\raggedright {nom}}} & "+" & ".join(str(n[x]) for x in "MOAIRQ")+f" & \\textbf{{{cat}}} & {sp:.2f} & {sm:.2f}\\\\\n")
    t.append("\\bottomrule\\end{tabular}\\end{table}\n")
    plt.figure(figsize=(6,5))
    for i,nom,n,cat,sp,sm in filas: plt.scatter(-sm,sp,color="#164638")
    pos=collections.defaultdict(list)
    for i,nom,n,cat,sp,sm in filas: pos[(round(-sm,2),round(sp,2))].append(i)
    for (x,y),ids in pos.items(): plt.annotate(", ".join(ids),(x,y),xytext=((-16,-10) if "F6" in ids else (5,5)),textcoords="offset points")
    plt.xlim(0,1.05); plt.ylim(0,1.05); plt.axvline(.5,color="gray",lw=.7); plt.axhline(.5,color="gray",lw=.7)
    plt.xlabel("Insatisfacción si falta |CS-|"); plt.ylabel("Satisfacción si existe CS+"); plt.tight_layout()
    plt.savefig("resultados/kano.png",dpi=180); plt.close()
    t.append("\\begin{center}\\includegraphics[width=0.7\\linewidth]{resultados/kano.png}\\end{center}\n")
    open("resultados/kano.tex","w",encoding="utf-8").write("".join(t))

if __name__=="__main__":
    os.makedirs("resultados",exist_ok=True)
    cuestionario()
    if len(sys.argv)>1: kano(sys.argv[1])
