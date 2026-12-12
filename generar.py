import os, json, sys
DRAFT=os.environ.get('BORRADOR')=='1'  # BORRADOR=1 bloquea a Google mientras pruebas
L=sys.argv[1] if len(sys.argv)>1 else 'es'; EN=L!='es'; OUT='sitio/'+L if EN else 'sitio'; PFX=L+'/' if EN else ''
# === EDITA ESTO Y VUELVE A EJECUTAR: python3 generar.py ===
NOMBRE="CalculaFácil"; DOMINIO="https://www.tudominio.com"
EMAIL="contacto@tudominio.com"; TITULAR="Tu nombre o empresa"
ADSENSE=""   # ejemplo: "ca-pub-1234567890123456"

# slug | categoría | nombre | campos (etiqueta=ejemplo; @ = fecha) | JavaScript | explicación
C = """porcentaje|Matemáticas|Porcentaje de una cantidad|Porcentaje=15;Cantidad=200|n(a*b/100)|Se multiplica la cantidad por el porcentaje y se divide entre 100. El 15 % de 200 es 30.
variacion-porcentual|Matemáticas|Variación porcentual|Valor inicial=80;Valor final=100|n((b-a)/a*100)+' %'|Resta el valor inicial al final y divide entre el inicial. Pasar de 80 a 100 es subir un 25 %.
regla-de-tres|Matemáticas|Regla de tres|Si A=3;equivale a B=12;entonces C=5|n(b*c/a)|En una proporción directa, el resultado es B por C dividido entre A.
promedio|Matemáticas|Promedio de tres números|Número 1=7;Número 2=8;Número 3=9|n((a+b+c)/3)|El promedio o media aritmética es la suma de los valores dividida entre cuántos son.
area-circulo|Matemáticas|Área de un círculo|Radio=5|n(Math.PI*a*a)|El área es pi por el radio al cuadrado, en las unidades del radio elevadas al cuadrado.
area-triangulo|Matemáticas|Área de un triángulo|Base=10;Altura=6|n(a*b/2)|Base por altura dividido entre dos. La altura debe ser perpendicular a la base.
hipotenusa|Matemáticas|Hipotenusa (Pitágoras)|Cateto a=3;Cateto b=4|n(Math.hypot(a,b))|La hipotenusa es la raíz cuadrada de la suma de los cuadrados de los catetos.
descuento|Dinero|Precio con descuento|Precio=80;Descuento %=25|n(a*(1-b/100))+' (ahorras '+n(a*b/100)+')'|Al precio original se le resta el porcentaje rebajado.
sumar-iva|Dinero|Sumar IVA|Precio sin IVA=100;IVA %=21|n(a*(1+b/100))|Multiplica la base por 1 más el tipo de IVA. Usa el tipo vigente en tu país.
quitar-iva|Dinero|Quitar IVA|Precio con IVA=121;IVA %=21|'Base: '+n(a/(1+b/100))+' · IVA: '+n(a-a/(1+b/100))|Para obtener la base se divide el total entre 1 más el tipo. No basta con restar el porcentaje.
propina|Dinero|Propina y cuenta dividida|Cuenta=60;Propina %=10;Personas=3|n(a*(1+b/100)/c)+' por persona'|Suma la propina a la cuenta y reparte el total entre los comensales.
prestamo|Finanzas|Cuota de préstamo o hipoteca|Importe=100000;Interés anual %=4;Años=20|(()=>{let i=b/1200,m=c*12,q=i?a*i/(1-Math.pow(1+i,-m)):a/m;return n(q)+' al mes · intereses '+n(q*m-a)})()|Usa el sistema de amortización francés, con cuota constante. No incluye comisiones ni seguros.
interes-compuesto|Finanzas|Interés compuesto|Capital=1000;Interés anual %=7;Años=10|n(a*Math.pow(1+b/100,c))|Los intereses de cada año se suman al capital y generan nuevos intereses. No considera impuestos.
interes-simple|Finanzas|Interés simple|Capital=1000;Interés anual %=5;Años=3|n(a*b/100*c)+' de interés'|El interés se calcula siempre sobre el capital inicial.
meta-de-ahorro|Finanzas|Meta de ahorro|Meta=5000;Ya ahorrado=500;Meses=12|n((a-b)/c)+' al mes'|Divide lo que falta entre los meses disponibles, sin contar rentabilidad.
margen|Negocios|Margen de ganancia|Coste=60;Precio de venta=100|n((b-a)/b*100)+' % de margen · '+n((b-a)/a*100)+' % sobre coste'|El margen se mide sobre el precio de venta; el recargo, sobre el coste.
punto-equilibrio|Negocios|Punto de equilibrio|Costes fijos=3000;Precio unitario=25;Coste variable unitario=10|n(Math.ceil(a/(b-c)))+' unidades'|Son las ventas necesarias para cubrir todos los costes, sin ganar ni perder.
roi|Negocios|Retorno de inversión (ROI)|Inversión=1000;Ingreso obtenido=1500|n((b-a)/a*100)+' %'|El ROI compara la ganancia neta con lo invertido.
salario-por-hora|Trabajo|Salario por hora|Sueldo mensual=1800;Horas por semana=40|n(a*12/(b*52))+' por hora'|Convierte el sueldo a anual y lo divide entre 52 semanas de trabajo. Es una aproximación.
imc|Salud|Índice de masa corporal (IMC)|Peso kg=70;Altura cm=170|n(a/Math.pow(b/100,2))|La OMS considera normal en adultos un IMC de 18,5 a 24,9. Es orientativo y no sustituye una valoración médica.
metabolismo-hombre|Salud|Metabolismo basal (hombre)|Peso kg=75;Altura cm=175;Edad=30|n(10*a+6.25*b-5*c+5)+' kcal/día'|Ecuación de Mifflin-St Jeor para adultos. Es una estimación del gasto en reposo.
metabolismo-mujer|Salud|Metabolismo basal (mujer)|Peso kg=62;Altura cm=163;Edad=30|n(10*a+6.25*b-5*c-161)+' kcal/día'|Ecuación de Mifflin-St Jeor para adultas. Es una estimación del gasto en reposo.
fecha-de-parto|Salud|Fecha probable de parto|Primer día de la última regla@=2026-09-01|f(new Date(+new Date(a)+280*864e5))|La regla de Naegele suma 280 días. Tu profesional sanitario puede ajustarla con una ecografía.
edad|Fechas|Calculadora de edad|Fecha de nacimiento@=2000-05-20|(()=>{let d=new Date(a),h=new Date(),y=h.getFullYear()-d.getUTCFullYear();if(h.getMonth()<d.getUTCMonth()||(h.getMonth()==d.getUTCMonth()&&h.getDate()<d.getUTCDate()))y--;return y+' años'})()|Cuenta los años cumplidos hasta hoy.
dias-entre-fechas|Fechas|Días entre dos fechas|Desde@=2026-01-01;Hasta@=2026-12-31|n(Math.round((new Date(b)-new Date(a))/864e5))+' días'|Cuenta los días naturales transcurridos, sin incluir el día inicial.
consumo-combustible|Hogar y coche|Consumo de combustible|Litros=40;Kilómetros=600|n(a/b*100)+' L/100 km'|Llena el depósito, recorre un trayecto y anota los litros al volver a llenarlo.
coste-viaje|Hogar y coche|Coste de un viaje en coche|Kilómetros=450;L/100 km=6;Precio por litro=1.6|n(a*b/100*c)|Estima el gasto en combustible. No incluye peajes ni desgaste.
consumo-electrico|Hogar y coche|Consumo eléctrico|Potencia W=1000;Horas al día=2;Precio kWh=0.2|n(a/1000*b*30*c)+' al mes'|Los kilovatios por las horas de uso dan los kWh; se calculan 30 días.
pintura|Hogar y coche|Pintura necesaria|Metros cuadrados=40;Manos=2;Rendimiento m²/L=10|n(a*b/c)+' litros'|Consulta el rendimiento en el envase y resta puertas y ventanas de la superficie.
nota-necesaria|Estudios|Nota necesaria en el examen final|Nota actual=6;Peso del final %=40;Nota deseada=7|n((c-a*(1-b/100))/(b/100))|Despeja la nota del final en una media ponderada."""

# magnitud: unidad=factor respecto a la unidad base
U={"Longitud":"milímetros=.001 centímetros=.01 metros=1 kilómetros=1000 pulgadas=.0254 pies=.3048 yardas=.9144 millas=1609.344 millas-náuticas=1852 micrómetros=.000001",
"Peso":"miligramos=.000001 gramos=.001 kilogramos=1 toneladas=1000 onzas=.028349523 libras=.45359237 stones=6.35029318 quilates=.0002",
"Área":"cm²=.0001 m²=1 km²=1000000 hectáreas=10000 acres=4046.8564 pies²=.09290304 pulgadas²=.00064516 millas²=2589988.11",
"Volumen":"mililitros=.001 centilitros=.01 litros=1 m³=1000 galones-EE.UU.=3.785411784 galones-UK=4.54609 pintas-EE.UU.=.473176473 tazas-EE.UU.=.2365882365 cucharadas=.0147867648 onzas-líquidas=.0295735296",
"Tiempo":"milisegundos=.001 segundos=1 minutos=60 horas=3600 días=86400 semanas=604800 años=31557600 décadas=315576000",
"Datos":"bits=.125 bytes=1 KB=1000 MB=1000000 GB=1000000000 TB=1000000000000 KiB=1024 MiB=1048576 GiB=1073741824",
"Velocidad":"m/s=1 km/h=.2777777778 mph=.44704 nudos=.514444444 pies/s=.3048",
"Energía":"julios=1 kilojulios=1000 calorías=4.184 kilocalorías=4184 Wh=3600 kWh=3600000 BTU=1055.056",
"Presión":"pascales=1 kPa=1000 bar=100000 atmósferas=101325 psi=6894.757 mmHg=133.322"}

CSS="""*{box-sizing:border-box}:root{--bg:#f5f7fb;--s:#fff;--t:#14213d;--a:#2447d8;--l:#d5dcea;--lcd:#d8ebd9;color-scheme:light}
@media(prefers-color-scheme:dark){:root{--bg:#0f1626;--s:#18223a;--t:#e8edf8;--a:#8fa8ff;--l:#2d3a59;--lcd:#1d3b2c;color-scheme:dark}}
body{margin:0;background:var(--bg);color:var(--t);font:17px/1.65 'Atkinson Hyperlegible',system-ui,sans-serif}a{color:var(--a)}
header,main,footer{max-width:960px;margin:auto;padding:18px}header{display:flex;justify-content:space-between;flex-wrap:wrap;border-bottom:3px solid var(--t)}header a{font-weight:700;text-decoration:none}
h1{font-size:clamp(1.8rem,5vw,2.8rem);line-height:1.15}input,select,button{font:inherit;width:100%;padding:12px;border:1px solid var(--l);border-radius:6px;background:var(--s);color:var(--t)}
label{display:block;margin:12px 0;font-weight:700}button{background:var(--t);color:var(--bg);cursor:pointer;font-weight:700}
.box{background:var(--s);border:1px solid var(--l);border-radius:14px;padding:20px;max-width:560px}
output{display:block;background:var(--lcd);padding:18px;margin-top:14px;border-radius:8px;text-align:right;font-size:1.8rem;font-weight:700;overflow-wrap:anywhere}
ul.g{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:4px 20px}ul.g li{padding:8px 0;border-bottom:1px solid var(--l)}footer{border-top:1px solid var(--l);margin-top:40px;font-size:.9rem}footer a{margin-right:14px;display:inline-block}"""

os.makedirs(OUT,exist_ok=True); urls=[]
from idiomas import LANG,TRK
NAMES={"es":"Español","en":"English","pt":"Português","fr":"Français","de":"Deutsch"}
D=LANG.get(L,{}); CE=D.get("CE",""); TO=D.get("TO","a"); TR=dict(zip(TRK,D.get("TR",[])))
UNK="milímetros centímetros metros kilómetros pulgadas pies yardas millas millas-náuticas micrómetros miligramos gramos kilogramos toneladas onzas libras quilates pies² pulgadas² millas² hectáreas mililitros centilitros litros galones-EE.UU. galones-UK pintas-EE.UU. tazas-EE.UU. cucharadas onzas-líquidas milisegundos segundos minutos horas días semanas años décadas nudos pies/s julios kilojulios calorías kilocalorías pascales atmósferas".split()
UN=dict(zip(UNK,D["UN"].split())) if EN else {}
MN=dict(zip(["Longitud","Peso","Área","Volumen","Tiempo","Datos","Velocidad","Energía","Presión"],D["MN"])) if EN else {}
CT=lambda m:D["CT"].replace("@",MN[m]) if EN else f"Conversor de {m.lower()}"
def tr(h):
    if EN:
        for k,v in TR.items(): h=h.replace(k,v)
    return h

def page(file,title,desc,body):
    FN='' if file=='index.html' else file
    ALT=''.join(f'<link rel="alternate" hreflang="{c}" href="{DOMINIO}/{c+"/" if c!="es" else ""}{FN}">' for c in NAMES)
    SWL=''.join(f'<a href="{("../" if EN else "")+(c+"/" if c!="es" else "")}{file}" hreflang="{c}">{n}</a>' for c,n in NAMES.items() if c!=L)
    ads=f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE}" crossorigin="anonymous"></script>' if ADSENSE else ''
    legal="".join(f'<a href="{u}.html">{t}</a>' for u,t in [("nosotros","Sobre nosotros"),("contacto","Contacto"),("privacidad","Privacidad"),("cookies","Cookies"),("terminos","Términos")])
    open(OUT+"/"+file,"w").write(tr(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | {NOMBRE}</title>{"<meta name=\"robots\" content=\"noindex,nofollow\">" if DRAFT else ""}<meta name="description" content="{desc}"><link rel="canonical" href="{DOMINIO}/{PFX}{FN}">{ALT}<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="{"../" if EN else ""}estilo.css">{ads}</head><body><header><a href="index.html">{NOMBRE}</a><a href="conversores.html">Conversores</a>{SWL}</header><main><h1>{title}</h1>{body}</main><footer>{legal}<p>© 2026 {NOMBRE}. Resultados orientativos.</p></footer></body></html>'))
    urls.append(file)

rows=[(p:=l.split("|",4))[:4]+p[4].rsplit("|",1) for l in C.split("\n")]
if EN:
    CAT=dict(zip(["Matemáticas","Dinero","Finanzas","Negocios","Trabajo","Salud","Fechas","Hogar y coche","Estudios"],D["CAT"]))
    E=[l.split("|") for l in CE.split("\n")]
    rows=[(a,CAT[c],E[i][0],";".join(t+("@" if o.split("=")[0].endswith("@") else "")+"="+o.split("=")[1] for t,o in zip(E[i][1].split(";"),fl.split(";"))),j,E[i][2]) for i,(a,c,_,fl,j,_) in enumerate(rows)]
for slug,cat,name,fields,js,text in rows:
    inp="";args=[]
    for k,fd in enumerate(fields.split(";")):
        lab,val=fd.split("="); date=lab.endswith("@"); v="abc"[k]; args.append(v)
        inp+=f'<label>{lab.rstrip("@")}<input id="{v}" type="{"date" if date else "number"}" step="any" value="{val}"></label>'
    rel="".join(f'<li><a href="{r[0]}.html">{r[2]}</a></li>' for r in rows if r[1]==cat and r[0]!=slug)
    script=f"""<script>const n=x=>Number.isFinite(x)?x.toLocaleString('es',{{maximumFractionDigits:2}}):NaN,f=d=>d.toLocaleDateString('es',{{timeZone:'UTC',dateStyle:'long'}});
function calc(){{const v={json.dumps(args)}.map(i=>document.getElementById(i));let r='Completa todos los campos';if(v.every(e=>e.value!=='')){{const[a,b,c]=v.map(e=>e.type=='date'?e.value:+e.value);r=String({js});if(/NaN|Infinity|∞|Invalid/.test(r))r='Revisa los datos'}}document.querySelector('output').textContent=r}}
document.addEventListener('input',calc);calc()</script>"""
    page(slug+".html",name,text.split(".")[0]+".",f'<div class="box">{inp}<output aria-live="polite"></output></div><h2>Cómo se calcula</h2><p>{text}</p>'+(f'<h2>Relacionadas</h2><ul class="g">{rel}</ul>' if rel else '')+script)

conv=[]
for i,(mag,spec) in enumerate(U.items()):
    units=[[UN.get(a,a).replace("-"," "),b] for a,b in (x.split("=") for x in spec.split())]; file=f"conversor-{i+1}.html"
    opts="".join(f'<option value="{v}">{u}</option>' for u,v in units)
    for x,(u,_) in enumerate(units):
        for y,(w,_) in enumerate(units):
            if x!=y: conv.append((f"{u} {TO} {w}",f"{file}#{x}-{y}"))
    table="".join(f"<li>1 {u} = {float(v)/float(units[0][1]):,.6g} {units[0][0]}</li>" for u,v in units[1:])
    page(file,CT(mag),CT(mag)+" online.",f'<div class="box"><label>Cantidad<input id="q" type="number" step="any" value="1"></label><label>De<select id="x">{opts}</select></label><label>A<select id="y">{opts}</select></label><output></output></div><h2>Equivalencias</h2><ul class="g">{table}</ul>'+"""<script>function go(){const r=q.value*x.value/y.value;document.querySelector('output').textContent=r.toLocaleString('es',{maximumSignificantDigits:8})+' '+y.selectedOptions[0].text}
function h(){const[i,j]=(location.hash.slice(1)||'0-1').split('-');x.selectedIndex=i;y.selectedIndex=j;go()}document.addEventListener('input',go);onhashchange=h;h()</script>""")

li=lambda it:'<ul class="g">'+"".join(f'<li><a href="{u}">{t}</a></li>' for t,u in it)+'</ul>'
cats="".join(f'<section><h2>{c}</h2>{li([(r[2],r[0]+".html") for r in rows if r[1]==c])}</section>' for c in dict.fromkeys(r[1] for r in rows))
total=len(rows)+len(conv)
page("conversores.html","Conversores de unidades","Todos los conversores de unidades.",li([(CT(m),f"conversor-{i+1}.html") for i,m in enumerate(U)]))
page("index.html",(D["IDX"].replace("#",str(total)) if EN else f"{total} calculadoras y conversiones gratis"),"Calculadoras online de dinero, salud, fechas, estudios y hogar.",f'<input id="s" type="search" placeholder="¿Qué quieres calcular? Ej.: IVA, millas a kilómetros" aria-label="Buscar"><div id="r"></div><div id="all">{cats}</div><script>const D={json.dumps([(r[2],r[0]+".html") for r in rows]+conv,ensure_ascii=False)},z=t=>t.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"");s.oninput=()=>{{const w=z(s.value).split(" ").filter(Boolean);all.hidden=!!w.length;const m=w.length?D.filter(d=>w.every(k=>z(d[0]).includes(k))).slice(0,40):[];r.innerHTML=w.length?(m.length?"<ul class=g>"+m.map(d=>`<li><a href="${{d[1]}}">${{d[0]}}</a></li>`).join("")+"</ul>":"<p>Sin resultados. Prueba con otra palabra.</p>"):""}}</script>')

if not EN: page("nosotros.html","Sobre nosotros","Quiénes somos.",f"<p>{NOMBRE} es un proyecto de {TITULAR} que reúne herramientas de cálculo gratuitas, explicadas en lenguaje sencillo. Si encuentras un error, escríbenos y lo revisaremos.</p>")
if not EN: page("contacto.html","Contacto","Cómo contactarnos.",f'<p>Dudas, errores o sugerencias: <a href="mailto:{EMAIL}">{EMAIL}</a></p>')
if not EN: page("privacidad.html","Política de privacidad","Tratamiento de datos.",f"""<p>Responsable: {TITULAR}, Colombia ({EMAIL}). Tratamos los datos conforme a la Ley 1581 de 2012 de Colombia y, para visitantes de otras regiones, según normas como el RGPD europeo. Actualizada en diciembre de 2026.</p><h2>Datos</h2><p>Los valores que escribes en las calculadoras se procesan en tu navegador y no se envían a nuestros servidores. El proveedor de alojamiento puede registrar datos técnicos, como la dirección IP, por seguridad. Si nos escribes, usamos tu correo para responderte.</p><h2>Publicidad</h2><p>Este sitio puede mostrar anuncios de Google AdSense. Proveedores externos, incluido Google, usan cookies para mostrar anuncios según tus visitas anteriores a este u otros sitios. Puedes desactivar la publicidad personalizada en <a href="https://adssettings.google.com">Ajustes de anuncios</a>. Consulta <a href="https://policies.google.com/technologies/partner-sites">cómo usa Google los datos</a>. El sitio carga tipografías desde Google Fonts.</p><h2>Tus derechos</h2><p>Puedes pedir acceso, rectificación, supresión, oposición o portabilidad escribiendo a {EMAIL}, y reclamar ante tu autoridad de protección de datos.</p>""")
if not EN: page("cookies.html","Política de cookies","Uso de cookies.",'<p>Las cookies son pequeños archivos que se guardan en tu dispositivo. Google y sus socios pueden usarlas para mostrar y medir anuncios. En las regiones donde la ley lo exige, se pide tu consentimiento antes. Puedes borrarlas o bloquearlas desde la configuración del navegador. <a href="https://policies.google.com/technologies/cookies">Más sobre las cookies de Google</a>.</p>')
if not EN: page("terminos.html","Términos de uso","Condiciones del sitio.","<p>Las herramientas son gratuitas e informativas. No constituyen asesoramiento médico, financiero, fiscal ni legal. Verifica los resultados antes de tomar decisiones. No garantizamos disponibilidad continua ni ausencia de errores, en la medida que permita la ley.</p>")

if EN:
    for f,t,d,b in D["LEG"]: page(f,t,d,b.replace("@N",NOMBRE).replace("@T",TITULAR).replace("@E",EMAIL))
open("sitio/estilo.css","w").write(CSS)
open("sitio/robots.txt","w").write(f"User-agent: *\n{"Disallow: /" if DRAFT else "Allow: /"}\nSitemap: {DOMINIO}/sitemap.xml\n{"".join(f"Sitemap: {DOMINIO}/{c}/sitemap.xml\n" for c in NAMES if c!="es")}")
open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{DOMINIO}/{PFX}{'' if u=='index.html' else u}</loc></url>" for u in urls)+"</urlset>")
if ADSENSE: open("sitio/ads.txt","w").write(f"google.com, {ADSENSE.replace('ca-','')}, DIRECT, f08c47fec0942fa0\n")
print(len(rows),len(conv),total,len(urls))
