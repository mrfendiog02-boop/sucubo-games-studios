SUC='/_blob/3b99149b449b340340380aee8384a765'
CXK='/_blob/762d6beaa12ebbd233b29c2fbc487274'
HELMET_FONTS='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&amp;family=Inter:wght@300;400;500;600&amp;display=swap" rel="stylesheet">'''
LINK='text-decoration: none'
def nav(cur, on_main=False):
    items=[('Inicio','#inicio' if on_main else 'Main.dc.html','inicio'),
           ('Juegos','#juegos' if on_main else 'Main.dc.html','juegos'),
           ('Estudio','#estudio' if on_main else 'Main.dc.html','estudio'),
           ('Noticias','Noticias.dc.html','noticias'),
           ('Contacto','Contacto.dc.html','contacto')]
    lis=[]
    for label,href,key in items:
        if key==cur:
            lis.append(f'<a href="{href}" aria-current="page" style="{LINK}; color: #D9B26A; border-bottom: 1px solid #D9B26A; padding-bottom: 4px">{label}</a>')
        else:
            lis.append(f'<a href="{href}" style="{LINK}">{label}</a>')
    sub = '#comunidad' if on_main else 'Main.dc.html'
    return f'''<header style="border-bottom: 1px solid #1E171B">
<nav aria-label="Principal" style="max-width: 1240px; margin: 0 auto; padding: 18px 32px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px 28px">
<a href="{'#inicio' if on_main else 'Main.dc.html'}" aria-label="SUCUBO GAMES STUDIOS, inicio" style="display: flex; align-items: center; {LINK}">
<img src="{SUC}" alt="" style="width: 48px; height: 48px; border-radius: 50%; object-fit: cover; object-position: 50% 22%; border: 1px solid #D9B26A">
</a>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 30px; font-size: 13px; font-weight: 500; letter-spacing: 0.16em; text-transform: uppercase">
{chr(10).join(lis)}
<a href="{sub}" style="{LINK}; border: 1px solid #D9B26A; color: #D9B26A; padding: 12px 20px; border-radius: 2px">Suscribirse</a>
</div>
</nav>
</header>'''
def footer(on_main=False):
    m='Main.dc.html'
    col=lambda t,links: f'''<div style="display: flex; flex-direction: column; gap: 12px">
<span style="font-size: 11px; font-weight: 600; letter-spacing: 0.3em; text-transform: uppercase; color: #D9B26A">{t}</span>
{chr(10).join(f'<a href="{h}" style="{LINK}; color: #C9BCC1">{l}</a>' for l,h in links)}
</div>'''
    return f'''<footer style="border-top: 1px solid #1E171B">
<div style="max-width: 1240px; margin: 0 auto; padding: 64px 32px 40px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 16px; max-width: 320px">
<img src="{SUC}" alt="SUCUBO GAMES STUDIOS" style="width: 96px; height: 96px; object-fit: contain">
<p style="margin: 0; color: #A99BA1; line-height: 1.7; font-size: 14px">Estudio independiente de videojuegos. Mundos que tientan, historias que no te sueltan.</p>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 56px; font-size: 14px">
{col('Estudio',[('Inicio','#inicio' if on_main else m),('Sobre nosotros','#estudio' if on_main else m),('Noticias','Noticias.dc.html'),('Contacto','Contacto.dc.html')])}
{col('Juegos',[('CRUXIAPOLIK','Cruxiapolis.dc.html'),('Próximos proyectos','#juegos' if on_main else m)])}
{col('Comunidad',[('Suscribirse','#comunidad' if on_main else m),('Redes sociales','Contacto.dc.html'),('Prensa','Contacto.dc.html')])}
</div>
</div>
<div style="max-width: 1240px; margin: 0 auto; padding: 24px 32px 40px; border-top: 1px solid #1E171B; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; font-size: 12px; letter-spacing: 0.08em; color: #8E8087">
<span>© 2026 SUCUBO GAMES STUDIOS. Todos los derechos reservados.</span>

</div>
</footer>'''
