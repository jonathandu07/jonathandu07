<p align="center"><a href="README.fr.md">Français</a>　·　<a href="README.md">English</a>　·　<a href="README.es.md">Español</a></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/dark.svg">
  <img src="docs/light.svg" width="100%" alt="Jonathan · Python / CAD / Web · 2027">
</picture>

<p align="center"><img src="./Jonathan%20-%20%20AMDG%20-%20BWF.png" width="72" alt="AMDG"></p>

<h3 align="center">Développeur full-stack · Dessinateur industriel · Formateur</h3>
<p align="center"><a href="https://jonathan-nac.fr/">Site personnel</a>　·　<a href="https://jonathandu07.github.io/jonathandu07/?lang=fr">Atelier interactif</a>　·　<a href="https://github.com/jonathandu07?tab=repositories">GitHub</a></p>

Du dessin industriel au développement web, mon fil conducteur est la conception. Je calcule avec Python, je modélise les pièces et les assemblages avec SOLIDWORKS et je développe des applications avec Django et Vue.

## Du dessin au code

[![Quelle distance parcourt le piston à 60° ?](profile-2027.svg)](https://jonathandu07.github.io/jonathandu07/?lang=fr)

**Quelle distance parcourt le piston à 60° ?** Avec une manivelle de 60 mm et une bielle de 210 mm, il parcourt 36,53 mm. Modifie une longueur pour voir la courbe évoluer. [→ Essayer](https://jonathandu07.github.io/jonathandu07/?lang=fr)

<details>
<summary>Python · Voir le calcul</summary>

```python
from math import cos, radians, sin, sqrt

def travel(angle_deg, radius=60, rod=210):
    angle = radians(angle_deg)
    offset = radius * sin(angle)
    reach = sqrt(rod**2 - offset**2)
    position = radius * cos(angle) + reach
    return radius + rod - position

curve = [travel(deg) for deg in range(361)]
assert curve[0] == curve[360] == 0 and curve[180] == 120
print(f"{curve[60]:.2f} mm")  # 36.53 mm
```

</details>

## Sélection publique

**6** dépôts · **0** ★ · **0** commits · **0** jours consécutifs jusqu’à aujourd’hui · 2026-12-26 UTC

Tous auteurs · branches par défaut · 365 derniers jours

![365 days](docs/activity.svg)

**30 derniers jours et 30 précédents** · 0 / 0 commits

**Lignes par langage** · PHP 4,538 · Python 4,097 · SCSS 2,126 · HTML 469 · JavaScript 342 · CSS 291

**Détection dans les dépendances** · bootstrap, symfony

| Dépôt | ★ | Forks | Dernier envoi | Version | CI¹ | Licence |
|---|---:|---:|---|---|---|---|
| [sterling_CAO](https://github.com/jonathandu07/sterling_CAO)  | 0 | 0 | 2025-08-18 | — | — | — |
| [FormationVideo_Django](https://github.com/jonathandu07/FormationVideo_Django)  | 0 | 0 | 2024-05-22 | — | — | — |
| [learn-latin](https://github.com/jonathandu07/learn-latin)  | 0 | 0 | 2022-11-28 | — | — | — |
| [Socket---Thread](https://github.com/jonathandu07/Socket---Thread)  | 0 | 0 | 2023-02-11 | — | — | — |
| [Vulcain](https://github.com/jonathandu07/Vulcain)  | 0 | 0 | 2022-11-09 | — | — | — |
| [Scraping-Formation](https://github.com/jonathandu07/Scraping-Formation)  | 0 | 0 | 2024-10-16 | — | — | — |

¹ Dernier workflow, tout type confondu. 📦 Archive.

Répartition par lignes comptées, commentaires et lignes vides compris.

PHP 38.3% · Python 34.5% · SCSS 17.9% · HTML 4.0% · JavaScript 2.9% · CSS 2.5%

<details>
<summary>Activité par langage · fichiers modifiés</summary>

| Langage | Dépôts | Début | Dernier | 0–29 d | 30–59 d | Δ |
|---|---:|---|---|---:|---:|---:|
| CSS | 3 | 2022-09-12 | 2024-10-14 | 0 | 0 | +0 |
| HTML | 1 | 2024-10-09 | 2024-10-16 | 0 | 0 | +0 |
| JavaScript | 2 | 2022-09-12 | 2024-10-14 | 0 | 0 | +0 |
| PHP | 2 | 2022-09-10 | 2022-11-28 | 0 | 0 | +0 |
| Python | 2 | 2023-02-11 | 2025-08-18 | 0 | 0 | +0 |
| SCSS | 2 | 2022-09-20 | 2024-10-14 | 0 | 0 | +0 |

</details>

## Compétences et outils

#### Python et applications de bureau

![Python](https://img.shields.io/badge/Python-305E88?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-0A4736?style=for-the-badge&logo=django&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-00786E?style=for-the-badge&logo=fastapi&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-262C36?style=for-the-badge&logo=flask&logoColor=white)
![Kivy](https://img.shields.io/badge/Kivy-394457?style=for-the-badge)
![Tkinter](https://img.shields.io/badge/Tkinter-305E88?style=for-the-badge&logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/PyQt5-27763D?style=for-the-badge&logo=qt&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-355D85?style=for-the-badge)

#### Interfaces web

![HTML5](https://img.shields.io/badge/HTML5-B83C19?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-175AA7?style=for-the-badge&logo=css&logoColor=white)
![SCSS](https://img.shields.io/badge/SCSS-9C3869?style=for-the-badge&logo=sass&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-755A00?style=for-the-badge&logo=javascript&logoColor=white)
![Vue.js](https://img.shields.io/badge/Vue.js-285745?style=for-the-badge&logo=vuedotjs&logoColor=white)
![HTMX](https://img.shields.io/badge/HTMX-3158AD?style=for-the-badge&logo=htmx&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-08677D?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-6735A8?style=for-the-badge&logo=bootstrap&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-5442AC?style=for-the-badge&logo=vite&logoColor=white)
![Figma](https://img.shields.io/badge/Figma-943C29?style=for-the-badge&logo=figma&logoColor=white)
![SVG](https://img.shields.io/badge/SVG-705503?style=for-the-badge&logo=svg&logoColor=white)

#### API et bases de données

![Django REST](https://img.shields.io/badge/Django%20REST-9D2235?style=for-the-badge&logo=django&logoColor=white)
![Django PWA](https://img.shields.io/badge/Django%20PWA-0A4736?style=for-the-badge&logo=django&logoColor=white)
![Django Webpush](https://img.shields.io/badge/Django%20Webpush-0A4736?style=for-the-badge&logo=django&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-264E70?style=for-the-badge)
![MySQL](https://img.shields.io/badge/MySQL-185477?style=for-the-badge&logo=mysql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-12587C?style=for-the-badge&logo=sqlite&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-32672C?style=for-the-badge&logo=nodedotjs&logoColor=white)

#### Conception mécanique

![SOLIDWORKS](https://img.shields.io/badge/SOLIDWORKS-A6202A?style=for-the-badge)
![Parametric CAD](https://img.shields.io/badge/Parametric%20CAD-153868?style=for-the-badge)
![2D Drafting](https://img.shields.io/badge/2D%20Drafting-254961?style=for-the-badge)
![3D Modelling](https://img.shields.io/badge/3D%20Modelling-176366?style=for-the-badge)
![Simulation](https://img.shields.io/badge/Simulation-554286?style=for-the-badge)

#### IA et modèles locaux

![Machine Learning](https://img.shields.io/badge/Machine%20Learning-193959?style=for-the-badge)
![Deep Learning](https://img.shields.io/badge/Deep%20Learning-9E400E?style=for-the-badge)
![Fine Tuning](https://img.shields.io/badge/Fine%20Tuning-634593?style=for-the-badge)
![Web Scraping](https://img.shields.io/badge/Web%20Scraping-384857?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-202834?style=for-the-badge&logo=ollama&logoColor=white)
![LM Studio](https://img.shields.io/badge/LM%20Studio-57489C?style=for-the-badge)
![GGUF](https://img.shields.io/badge/GGUF-255E59?style=for-the-badge)

#### Réseaux et sécurité

![Sockets](https://img.shields.io/badge/Sockets-234A6B?style=for-the-badge)
![P2P](https://img.shields.io/badge/P2P-215953?style=for-the-badge)
![SMTP](https://img.shields.io/badge/SMTP-465778?style=for-the-badge)
![Tor](https://img.shields.io/badge/Tor-683E83?style=for-the-badge&logo=torproject&logoColor=white)
![CSP](https://img.shields.io/badge/CSP-334B61?style=for-the-badge)

#### Automatisation et déploiement

![Docker](https://img.shields.io/badge/Docker-145DB3?style=for-the-badge&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/Git-B43B22?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-242932?style=for-the-badge&logo=github&logoColor=white)
![GitLab](https://img.shields.io/badge/GitLab-9E401B?style=for-the-badge&logo=gitlab&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-28579B?style=for-the-badge)
![Bash](https://img.shields.io/badge/Bash-365F32?style=for-the-badge&logo=gnubash&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-145E9B?style=for-the-badge)
![Nginx](https://img.shields.io/badge/Nginx-007339?style=for-the-badge&logo=nginx&logoColor=white)


Je fais tourner des modèles locaux avec Ollama et LM Studio, automatise des tâches avec Python et PowerShell et utilise SVG pour mes illustrations techniques.

## Formations en français

- **01** · Bases — Python, HTML, CSS, SEO, SQL, Git, GitHub, GitLab, Figma.
- **02** · Applications — SCSS, JavaScript, Vue, HTMX, Tailwind, Django REST, PWA, Webpush, Flask, FastAPI, Kivy, Tkinter, PyQt5, Pygame.
- **03** · Approfondissement — Python, scraping, machine learning, deep learning, fine-tuning, Docker, Bash, PowerShell, VS Code, Nginx.
- **04** · SOLIDWORKS — Pièces, assemblages, mise en plan, simulation, rendu et gestion de projet.

> **Python** · Avec Python 3.10+, zip(strict=True) signale les listes de longueurs différentes.

<details>
<summary>Exercice de la semaine · Trouver la course pour un rayon de manivelle de 35 mm</summary>

**S = 2r = 70 mm**

</details>

---

Bac pro dessin industriel → BTS Conception de produits industriels → Développement web · FR / ES
