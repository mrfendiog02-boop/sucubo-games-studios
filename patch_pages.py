import re, sys
sys.path.insert(0,'/home/claude/site')
from common import *
P='/mnt/user-data/outputs/artifacts/98bea9a6-7e3b-43ee-98f2-93f1588dc01a/project/'
def swap(s,tag,new):
    a=s.index(f'<{tag} '); b=s.index(f'</{tag}>',a)+len(f'</{tag}>'); return s[:a]+new+s[b:]
# MAIN
s=open(P+'Main.dc.html',encoding='utf-8').read()
s=swap(s,'header',nav('inicio',on_main=True))
s=swap(s,'footer',footer(on_main=True))
news='''<section id="noticias" style="border-top: 1px solid #1E171B">
<div style="max-width: 1240px; margin: 0 auto; padding: 112px 32px; display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 24px">
<div style="display: flex; flex-direction: column; gap: 16px">
<p style="margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.42em; text-transform: uppercase; color: #D9B26A">03 — Noticias</p>
<h2 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: clamp(32px, 4vw, 52px); letter-spacing: 0.03em">Desde el estudio</h2>
</div>
<a href="Noticias.dc.html" style="text-decoration: none; font-size: 13px; font-weight: 600; letter-spacing: 0.18em; text-transform: uppercase; border-bottom: 1px solid #D9B26A; padding-bottom: 6px">Todas las noticias →</a>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px">
<a href="Noticias.dc.html" style="text-decoration: none; border: 1px solid #241B20; background: #0E0B0D; padding: 32px; display: flex; flex-direction: column; gap: 14px">
<span style="font-size: 11px; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: #D9B26A">Juegos · 25 nov 2026</span>
<span style="font-family: Cinzel, serif; font-size: 22px; line-height: 1.3; color: #F4EEF0">CRUXIAPOLIS ahora es CRUXIAPOLIK</span>
<span style="color: #A99BA1; line-height: 1.7">Nuestro juego de gran estrategia estrena nombre y emblema.</span>
</a>
<a href="Noticias.dc.html" style="text-decoration: none; border: 1px solid #241B20; background: #0E0B0D; padding: 32px; display: flex; flex-direction: column; gap: 14px">
<span style="font-size: 11px; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: #D9B26A">Devlog · 25 nov 2026</span>
<span style="font-family: Cinzel, serif; font-size: 22px; line-height: 1.3; color: #F4EEF0">Así va CRUXIAPOLIK</span>
<span style="color: #A99BA1; line-height: 1.7">Estamos centrados en el modo un jugador. Te contamos en qué punto está.</span>
</a>
<a href="Noticias.dc.html" style="text-decoration: none; border: 1px solid #241B20; background: #0E0B0D; padding: 32px; display: flex; flex-direction: column; gap: 14px">
<span style="font-size: 11px; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: #D9B26A">Estudio · 25 nov 2026</span>
<span style="font-family: Cinzel, serif; font-size: 22px; line-height: 1.3; color: #F4EEF0">Nace SUCUBO GAMES STUDIOS</span>
<span style="color: #A99BA1; line-height: 1.7">Abrimos nuestra web oficial. Aquí contaremos cómo hacemos nuestros juegos.</span>
</a>
</div>
</div>
</section>

'''
s=s.replace('CRUXIAPOLIS ahora es CRUXIAPOLIK','CRUXIAPOLIS ahora es CRUXIAPOLIK')
i=s.index('<section id="comunidad"'); s=s[:i]+news+s[i:]
s=s.replace('03 — Comunidad','04 — Comunidad')
open(P+'Main.dc.html','w',encoding='utf-8').write(s)
# GAME PAGE
s=open(P+'Cruxiapolis.dc.html',encoding='utf-8').read()
sub='''<div style="border-bottom: 1px solid #1E171B; background: #0C090B">
<nav aria-label="Secciones de CRUXIAPOLIK" style="max-width: 1240px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 28px; font-size: 12px; font-weight: 500; letter-spacing: 0.16em; text-transform: uppercase">
<a href="Main.dc.html" style="text-decoration: none; color: #A99BA1">Juegos</a>
<span aria-hidden="true" style="color: #5A4A52">/</span>
<span style="color: #D9B26A">CRUXIAPOLIK</span>
<span style="flex: 1 1 auto"></span>
<a href="#mecanicas" style="text-decoration: none">Mecánicas</a>
<a href="#galeria" style="text-decoration: none">Galería</a>
<a href="#hoja-de-ruta" style="text-decoration: none">Hoja de ruta</a>
<a href="#acceso" style="text-decoration: none; color: #D9B26A">Acceso anticipado</a>
</nav>
</div>'''
s=swap(s,'header',nav('juegos')+'\n'+sub)
s=swap(s,'footer',footer())
s=s.replace('<section style="border-top: 1px solid #1E171B; background: #0C090B">\n<div style="max-width: 1240px; margin: 0 auto; padding: 112px 32px; display: flex; flex-direction: column; gap: 48px">\n<div style="display: flex; flex-direction: column; gap: 16px">\n<p style="margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.42em; text-transform: uppercase; color: #D9B26A">02 — Galería',
 '<section id="galeria" style="border-top: 1px solid #1E171B; background: #0C090B">\n<div style="max-width: 1240px; margin: 0 auto; padding: 112px 32px; display: flex; flex-direction: column; gap: 48px">\n<div style="display: flex; flex-direction: column; gap: 16px">\n<p style="margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.42em; text-transform: uppercase; color: #D9B26A">02 — Galería')
assert 'id="galeria"' in s
open(P+'Cruxiapolis.dc.html','w',encoding='utf-8').write(s)
print('ok')
