from collect import *
from datetime import timedelta
import sys
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
today=datetime.now(timezone.utc).date()
langs=['en','fr','es']
def t(s):return s.split('|')[i]
def link(r):return f"[{r['name']}](https://github.com/{OWNER}/{r['name']})"
def diagram(days):
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 178"><rect width="920" height="178" rx="14" fill="#081933"/>']
    for d in reversed(range(365)):
        k=364-d
        x=24+(k//7)*16.4
        y=40+k%7*17
        n=days[d]
        color=['#1b3450','#397f87','#60c8bb','#f4c368'][min(n,3)]
        if (today-timedelta(days=d)).day==1 and k<350:
            svg.append(f'<text x="{x}" y="25" fill="#abc7df" font-family="monospace" font-size="13">{today-timedelta(days=d):%m}</text>')
        svg.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="3" fill="{color}"><title>{today-timedelta(days=d)} · {n}</title></rect>')
    Path('docs/activity.svg').write_text(''.join(svg)+'</svg>')
def stats():
    if not rows:
        Path("docs/activity.svg").unlink(missing_ok=True)
        return t('Public data will appear after a successful refresh.|Les données publiques apparaîtront après une actualisation réussie.|Los datos públicos aparecerán después de una actualización correcta.')
    ds=Counter()
    hr=Counter()
    loc=Counter()
    for r in rows:
        ds.update({int(k):v for k,v in r['days'].items()})
        hr.update({int(k):v for k,v in r['hours'].items()})
        loc.update(r['lines'])
    diagram(ds)
    streak=0
    while ds[streak]:streak+=1
    out=f"**{len(rows)}** {t('repositories|dépôts|repositorios')} · **{sum(r['stars'] for r in rows)}** ★ · **{sum(ds.values())}** commits · **{streak}** {t('consecutive days through today|jours consécutifs jusqu’à aujourd’hui|días consecutivos hasta hoy')} · {today} UTC\n\n"
    out+=t('All authors · default branches · rolling 365 days|Tous auteurs · branches par défaut · 365 derniers jours|Todos los autores · ramas predeterminadas · últimos 365 días')
    out+='\n\n![365 days](docs/activity.svg)\n\n'
    out+=t("**Last 30 days vs previous 30**|**30 derniers jours et 30 précédents**|**Últimos 30 días y 30 anteriores**")+f" · {sum(ds[j] for j in range(30))} / {sum(ds[j] for j in range(30,60))} commits\n\n"
    out+=t('**Lines by language**|**Lignes par langage**|**Líneas por lenguaje**')+' · '+ ' · '.join(f'{k} {v:,}' for k,v in loc.most_common())+'\n\n'
    out+=t('**Manifest matches**|**Détection dans les dépendances**|**Coincidencias en dependencias**')+' · '+(', '.join(sorted(set(x for r in rows for x in r['tech']))) or '—')
    out+='\n\n| '+t('Repository|Dépôt|Repositorio')+' | ★ | Forks | '+t('Last push|Dernier envoi|Último envío')+' | '+t('Release|Version|Versión')+' | CI¹ | '+t('License|Licence|Licencia')+' |\n|---|---:|---:|---|---|---|---|\n'
    for r in sorted(rows,key=lambda a:-a['stars']):
        out+=f"| {link(r)} {'📦' if r['archived'] else ''} | {r['stars']} | {r['forks']} | {r['updated']} | {r['release']} | {r['ci']} | {r['license']} |\n"
    out+='\n¹ '+t('Latest workflow, any type. 📦 Archived.|Dernier workflow, tout type confondu. 📦 Archive.|Último flujo, de cualquier tipo. 📦 Archivo.')
    out+='\n\n'+t('Language share by counted lines, including comments and blank lines.|Répartition par lignes comptées, commentaires et lignes vides compris.|Distribución por líneas contadas, incluidos comentarios y líneas vacías.')+'\n\n'
    out+=' · '.join(f'{k} {100*v/max(1,sum(loc.values())):.1f}%' for k,v in loc.most_common())
    out+='\n\n<details>\n<summary>'+t('Language activity · file changes|Activité par langage · fichiers modifiés|Actividad por lenguaje · archivos modificados')+'</summary>\n\n'
    out+='| '+t('Language|Langage|Lenguaje')+' | '+t('Repositories|Dépôts|Repositorios')+' | '+t('First|Début|Inicio')+' | '+t('Latest|Dernier|Último')+' | 0–29 d | 30–59 d | Δ |\n|---|---:|---|---|---:|---:|---:|\n'
    for k in sorted(set(k for r in rows for k in r['history'])):
        records=[r['history'][k] for r in rows if k in r['history']]
        a,b=sum(x[2] for x in records),sum(x[3] for x in records)
        out+=f"| {k} | {len(records)} | {min(x[0] for x in records)} | {max(x[1] for x in records)} | {a} | {b} | {a-b:+d} |\n"
    out+='\n</details>'
    return out
def page():
    titles=['Python & desktop applications|Python et applications de bureau|Python y aplicaciones de escritorio','Web interfaces|Interfaces web|Interfaces web','APIs & databases|API et bases de données|API y bases de datos','Mechanical design|Conception mécanique|Diseño mecánico','AI & local models|IA et modèles locaux|IA y modelos locales','Networking & security|Réseaux et sécurité|Redes y seguridad','Automation & deployment|Automatisation et déploiement|Automatización y despliegue']
    badges=Path('tools/badges.txt').read_text().splitlines()
    assert len(badges)==51
    sections=[]
    pos=0
    for label,count in zip(titles,[8,11,7,5,7,5,8]):
        sections.append('#### '+t(label)+'\n\n'+'\n'.join(badges[pos:pos+count]))
        pos+=count
    lab=f'https://{OWNER}.github.io/{OWNER}/?lang={langs[i]}'
    lesson=t('How far does a piston move at 60°?|Quelle distance parcourt le piston à 60° ?|¿Cuánto se desplaza el pistón a 60°?')
    tips=['Use zip(strict=True) to catch mismatched lists in Python 3.10+.|Avec Python 3.10+, zip(strict=True) signale les listes de longueurs différentes.|En Python 3.10+, zip(strict=True) detecta listas de distinta longitud.','Use math.hypot(x, y) to compute a planar distance.|Calculez une distance plane avec math.hypot(x, y).|Calcula una distancia plana con math.hypot(x, y).','Convert degrees with math.radians before calling sin.|Convertissez les degrés avec math.radians avant d’appeler sin.|Convierte grados con math.radians antes de llamar a sin.','Compare rounded measurements with math.isclose and an explicit tolerance.|Comparez les mesures avec math.isclose et une tolérance explicite.|Compara medidas con math.isclose y una tolerancia explícita.']
    radius=25+5*((today.toordinal()//7)%12)
    return f"""<p align="center"><a href="README.fr.md">Français</a>　·　<a href="README.md">English</a>　·　<a href="README.es.md">Español</a></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/dark.svg">
  <img src="docs/light.svg" width="100%" alt="Jonathan · Python / CAD / Web · 2027">
</picture>

<p align="center"><img src="./Jonathan%20-%20%20AMDG%20-%20BWF.png" width="72" alt="AMDG"></p>

<h3 align="center">{t('Full-stack developer · Mechanical designer · Instructor|Développeur full-stack · Dessinateur industriel · Formateur|Desarrollador full-stack · Diseñador mecánico · Formador')}</h3>
<p align="center"><a href="https://jonathan-nac.fr/">{t('Website|Site personnel|Sitio web')}</a>　·　<a href="{lab}">{t('Interactive lab|Atelier interactif|Taller interactivo')}</a>　·　<a href="https://github.com/{OWNER}?tab=repositories">GitHub</a></p>

{t('I trained in industrial drafting and product design before moving into web development. I use Python for calculations, SOLIDWORKS for parts and assemblies, and Django and Vue for web applications.|Du dessin industriel au développement web, mon fil conducteur est la conception. Je calcule avec Python, je modélise les pièces et les assemblages avec SOLIDWORKS et je développe des applications avec Django et Vue.|Me formé en dibujo industrial y diseño de productos antes de dedicarme al desarrollo web. Utilizo Python para los cálculos, SOLIDWORKS para las piezas y los conjuntos, y Django y Vue para las aplicaciones web.')}

## {t('From drawing to code|Du dessin au code|Del dibujo al código')}

[![{lesson}](profile-2027.svg)]({lab})

**{lesson}** {t('With a 60 mm crank and a 210 mm rod, the answer is 36.53 mm. Change either length and watch the curve move.|Avec une manivelle de 60 mm et une bielle de 210 mm, il parcourt 36,53 mm. Modifie une longueur pour voir la courbe évoluer.|Con una manivela de 60 mm y una biela de 210 mm recorre 36,53 mm. Cambia una longitud para ver cómo varía la curva.')} [→ {t('Try it|Essayer|Probar')}]({lab})

<details>
<summary>Python · {t('View calculation|Voir le calcul|Ver el cálculo')}</summary>

{Path('tools/example.md').read_text().strip()}

</details>

## {t('Public selection|Sélection publique|Selección pública')}

{stats()}

## {t('Skills & tools|Compétences et outils|Competencias y herramientas')}

{chr(10).join(s+chr(10) for s in sections)}

{t('I run local models with Ollama and LM Studio, automate tasks with Python and PowerShell, and use SVG for technical illustrations.|Je fais tourner des modèles locaux avec Ollama et LM Studio, automatise des tâches avec Python et PowerShell et utilise SVG pour mes illustrations techniques.|Ejecuto modelos locales con Ollama y LM Studio, automatizo tareas con Python y PowerShell y utilizo SVG para ilustraciones técnicas.')}

## {t('Teaching in French|Formations en français|Formación en francés')}

- **01** · {t('Foundations|Bases|Fundamentos')} — Python, HTML, CSS, SEO, SQL, Git, GitHub, GitLab, Figma.
- **02** · {t('Applications|Applications|Aplicaciones')} — SCSS, JavaScript, Vue, HTMX, Tailwind, Django REST, PWA, Webpush, Flask, FastAPI, Kivy, Tkinter, PyQt5, Pygame.
- **03** · {t('Advanced|Approfondissement|Avanzado')} — Python, scraping, machine learning, deep learning, fine-tuning, Docker, Bash, PowerShell, VS Code, Nginx.
- **04** · SOLIDWORKS — {t('Parts, assemblies, drawings, simulation, rendering and project management.|Pièces, assemblages, mise en plan, simulation, rendu et gestion de projet.|Piezas, conjuntos, planos, simulación, renderizado y gestión de proyectos.')}

> **Python** · {t(tips[today.toordinal()%len(tips)])}

<details>
<summary>{t('Weekly exercise · Find the stroke for a crank radius of|Exercice de la semaine · Trouver la course pour un rayon de manivelle de|Ejercicio semanal · Calcula la carrera para un radio de manivela de')} {radius} mm</summary>

**S = 2r = {radius*2} mm**

</details>

---

{t('Industrial drafting → BTS in Industrial Product Design → Web development|Bac pro dessin industriel → BTS Conception de produits industriels → Développement web|Dibujo industrial → BTS en diseño de productos industriales → Desarrollo web')} · FR / ES
"""
if __name__=='__main__':
    preview='--preview' in sys.argv
    try:
        rows=[] if preview else collect(today)
    except Exception as error:
        print("::warning::Public refresh unavailable. Clearing live data.",type(error).__name__)
        rows=[]
    if preview:
        # Seed files contain only manually verified public links. Never fabricate metrics.
        data=json.loads(Path('docs/data.js').read_text().split('=',1)[1].strip().rstrip(';'))['repos']
    else:data=rows
    for i,name in enumerate(['README.md','README.fr.md','README.es.md']):
        text=page()
        if preview:text=text.replace('## '+t('Skills & tools|Compétences et outils|Competencias y herramientas'),' · '.join(map(link,data))+'\n\n## '+t('Skills & tools|Compétences et outils|Competencias y herramientas'))
        Path(name).write_text(text)
    Path('docs/data.js').write_text('window.PUBLIC='+json.dumps(dict(date=str(today),repos=data))+';\n')

