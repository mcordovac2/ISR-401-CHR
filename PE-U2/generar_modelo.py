"""Genera modelo_conceptual.drawio y modelo_conceptual.png desde una sola definicion."""
import os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from xml.sax.saxutils import quoteattr
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=220; H=34; L=20
C={ # nombre:(x,y,atributos)
"Propietario":(0,0,["idPropietario","nombre","telefono"]),
"Propiedad":(330,0,["idPropiedad","direccion","modalidadServicios"]),
"Aviso":(660,0,["idAviso","fechaEnvio","tipo","mensaje"]),
"IncidenteConvivencia":(990,0,["idIncidente","fecha","tipo","descripcion","estado"]),
"CargoServicio":(0,230,["idCargo","periodo","servicio","monto","formaReparto"]),
"Habitacion":(330,230,["idHabitacion","numero","valorArriendo","estadoDisponibilidad"]),
"ReporteDano":(660,230,["idReporte","fechaReporte","descripcion","foto","urgencia","estado"]),
"Reparacion":(990,230,["idReparacion","fechaProgramada","responsable","costo","fechaRealizada"]),
"Pago":(0,480,["idPago","periodo","fechaVencimiento","fechaPago","monto","medio","estado"]),
"Contrato":(330,480,["idContrato","fechaInicio","fechaFin","modalidad","estado"]),
"Arrendatario":(660,480,["idArrendatario","nombre","cedula","telefono"]),
}
def h(n): return H+L*len(C[n][2])+10
# (origen, destino, nombre, mult_origen, mult_destino, puntos [(x,y)...])
A=[
("Propietario","Propiedad","administra","1","1..*",[(220,50),(330,50)]),
("Propiedad","Habitacion","contiene","1","1..*",[(440,h("Propiedad")),(440,230)]),
("Propiedad","Aviso","emite","1","0..*",[(550,50),(660,50)]),
("Propiedad","IncidenteConvivencia","registra","1","0..*",[(500,0),(500,-40),(1100,-40),(1100,0)]),
("Habitacion","Contrato","se arrienda en","1","0..*",[(440,230+h("Habitacion")),(440,480)]),
("Arrendatario","Contrato","firma","1","0..*",[(660,540),(550,540)]),
("Contrato","Pago","genera","1","0..*",[(330,560),(220,560)]),
("Contrato","CargoServicio","incluye","1","0..*",[(330,500),(110,420),(110,230+h("CargoServicio"))]),
("Habitacion","ReporteDano","presenta","1","0..*",[(550,290),(660,290)]),
("Arrendatario","ReporteDano","reporta","1","0..*",[(770,480),(770,230+h("ReporteDano"))]),
("ReporteDano","Reparacion","origina","1","0..*",[(880,290),(990,290)]),
("Arrendatario","IncidenteConvivencia","involucra","1..*","0..*",[(880,540),(1245,540),(1245,60),(1210,60)]),
]
fig,ax=plt.subplots(figsize=(13.2,7.8),dpi=220)
ax.set_xlim(-10,1265); ax.set_ylim(670,-60); ax.axis("off"); ax.set_aspect("equal")
for s,t,n,ms,mt,p in A:
    ax.plot(*zip(*p),color="#527B68",lw=1.1,zorder=1)
    for (a,b,m) in ((p[0],p[1],ms),(p[-1],p[-2],mt)):
        dx,dy=b[0]-a[0],b[1]-a[1]; d=(dx*dx+dy*dy)**.5
        x=a[0]+dx/d*16; y=a[1]+dy/d*16
        ax.text(x+(14 if dx==0 else 0),y-(0 if dx==0 else 9),m,fontsize=7.5,ha="center",va="center",zorder=4)
    seg=max(zip(p,p[1:]),key=lambda q:abs(q[0][0]-q[1][0])+abs(q[0][1]-q[1][1]))
    ax.text((seg[0][0]+seg[1][0])/2,(seg[0][1]+seg[1][1])/2,n,fontsize=7,style="italic",color="#164638",
            ha="center",va="center",bbox=dict(fc="white",ec="none",pad=1),zorder=3)
for n,(x,y,at) in C.items():
    ax.add_patch(Rectangle((x,y),W,h(n),fc="white",ec="#164638",lw=1.2,zorder=2))
    ax.add_patch(Rectangle((x,y),W,H,fc="#164638",ec="#164638",zorder=2))
    ax.text(x+W/2,y+H/2,n,color="white",weight="bold",fontsize=9,ha="center",va="center",zorder=3)
    for i,a in enumerate(at): ax.text(x+10,y+H+15+L*i,a,fontsize=8,va="center",zorder=3)
plt.savefig("modelo_conceptual.png",bbox_inches="tight",pad_inches=0.1)
# drawio
c=['<mxCell id="0"/>','<mxCell id="1" parent="0"/>']
for n,(x,y,at) in C.items():
    c.append(f'<mxCell id="{n}" value="{n}" style="swimlane;startSize={H};fillColor=#EDF3EF;strokeColor=#164638;fontStyle=1" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{W}" height="{h(n)}" as="geometry"/></mxCell>')
    c.append(f'<mxCell id="{n}_a" value={quoteattr("<br>".join(at))} style="text;html=1;spacingLeft=8;verticalAlign=top" vertex="1" parent="{n}"><mxGeometry y="{H}" width="{W}" height="{h(n)-H}" as="geometry"/></mxCell>')
for i,(s,t,n,ms,mt,p) in enumerate(A):
    def rel(n_,pt): x,y,_=C[n_]; return (pt[0]-x)/W,(pt[1]-y)/h(n_)
    ex,ey=rel(s,p[0]); ix,iy=rel(t,p[-1])
    pts="".join(f'<mxPoint x="{a}" y="{b}"/>' for a,b in p[1:-1])
    c.append(f'<mxCell id="e{i}" value="{n}" style="endArrow=none;html=1;rounded=0;strokeColor=#527B68;labelBackgroundColor=#FFFFFF;exitX={ex:.3f};exitY={ey:.3f};entryX={ix:.3f};entryY={iy:.3f}" edge="1" parent="1" source="{s}" target="{t}"><mxGeometry relative="1" as="geometry"><Array as="points">{pts}</Array></mxGeometry></mxCell>')
    for k,(m,pos) in enumerate(((ms,-0.85),(mt,0.85))):
        c.append(f'<mxCell id="e{i}_{k}" value="{m}" style="edgeLabel;html=1" vertex="1" connectable="0" parent="e{i}"><mxGeometry x="{pos}" relative="1" as="geometry"/></mxCell>')
open("modelo_conceptual.drawio","w").write('<mxfile><diagram name="Modelo conceptual"><mxGraphModel><root>'+"".join(c)+'</root></mxGraphModel></diagram></mxfile>')
