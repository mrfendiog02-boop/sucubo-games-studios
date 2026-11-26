import sys; sys.path.insert(0,'/home/claude/site')
from common import *
P='/mnt/user-data/outputs/artifacts/98bea9a6-7e3b-43ee-98f2-93f1588dc01a/project/'
BASE_STYLE='''<style>
body{margin:0;background:#09070A}
a{color:#F4EEF0;transition:color .2s}a:hover{color:#D9B26A}
</style>'''
def page(title, cur, content, props, logic):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{HELMET_FONTS}
{BASE_STYLE}
</helmet>
<div style="min-height: 100vh; background: #09070A; color: #F4EEF0; font-family: Inter, system-ui, sans-serif; font-weight: 300">
{nav(cur)}
{content}
{footer()}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{logic}
</script>
</body>
</html>
'''
EYEBROW='margin: 0; font-size: 12px; font-weight: 500; letter-spacing: 0.42em; text-transform: uppercase; color: #D9B26A'
H1='margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: clamp(36px, 5vw, 64px); letter-spacing: 0.03em; line-height: 1.1'
# ---------------- NOTICIAS ----------------
news_content=f'''<section style="border-bottom: 1px solid #1E171B; background: radial-gradient(ellipse 55% 70% at 50% 0%, #220A13 0%, #09070A 70%)">
<div style="max-width: 1240px; margin: 0 auto; padding: 88px 32px 72px; display: flex; flex-direction: column; gap: 20px">
<p style="{EYEBROW}">Noticias y devlog</p>
<h1 style="{H1}">Desde el estudio</h1>
<p style="margin: 0; max-width: 620px; font-size: 18px; line-height: 1.7; color: #C9BCC1">Anuncios, avances de desarrollo y todo lo que pasa en SUCUBO GAMES STUDIOS, contado por quienes hacemos los juegos.</p>
</div>
</section>

<section>
<div style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 112px; display: flex; flex-direction: column; gap: 48px">

<article style="display: flex; flex-wrap: wrap; border: 1px solid #241B20; background: #0E0B0D">
<div style="flex: 1 1 420px; min-width: 0; min-height: 340px; display: flex; align-items: center; justify-content: center; background: radial-gradient(ellipse 60% 60% at 50% 45%, #2A1218 0%, #0D090B 75%); border-right: 1px solid #241B20">
<img src="{CXK}" alt="Nuevo emblema de CRUXIAPOLIK: cruz coronada dorada dentro de un círculo" style="width: 60%; max-width: 300px; height: auto; display: block; margin: 40px 0">
</div>
<div style="flex: 1 1 460px; min-width: 0; padding: 48px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: center; gap: 18px">
<span style="font-size: 11px; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: #D9B26A">Destacado · Juegos · 25 nov 2026</span>
<h2 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: clamp(26px, 3vw, 38px); line-height: 1.25">CRUXIAPOLIS ahora es CRUXIAPOLIK</h2>
<p style="margin: 0; color: #C9BCC1; font-size: 17px; line-height: 1.75">Nuestro juego de gran estrategia estrena nombre y emblema. Cambiamos la última letra por una K y lo acompañamos de una nueva insignia: una cruz coronada en oro dentro de un doble círculo, más sobria y con más carácter.</p>
<a href="Cruxiapolis.dc.html" style="align-self: flex-start; text-decoration: none; font-size: 13px; font-weight: 600; letter-spacing: 0.18em; text-transform: uppercase; border-bottom: 1px solid #D9B26A; padding-bottom: 6px">Ver la página del juego →</a>
</div>
</article>

<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px">
<h2 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: 28px">Todas las entradas</h2>
<div role="group" aria-label="Filtrar por categoría" style="display: flex; flex-wrap: wrap; gap: 8px">
<sc-for list="{{{{ filters }}}}" as="f" hint-placeholder-count="4">
<button type="button" onClick="{{{{ f.pick }}}}" aria-pressed="{{{{ f.pressed }}}}" style="{{{{ f.style }}}}">{{{{ f.label }}}}</button>
</sc-for>
</div>
</div>

<div style="display: flex; flex-direction: column; border-top: 1px solid #241B20">
<sc-for list="{{{{ posts }}}}" as="p" hint-placeholder-count="3">
<article style="display: flex; flex-wrap: wrap; gap: 12px 40px; padding: 32px 0; border-bottom: 1px solid #241B20">
<div style="flex: 0 0 200px; display: flex; flex-direction: column; gap: 6px">
<span style="font-size: 11px; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: #D9B26A">{{{{ p.tag }}}}</span>
<span style="font-size: 14px; color: #A99BA1">{{{{ p.date }}}}</span>
</div>
<div style="flex: 1 1 480px; min-width: 0; display: flex; flex-direction: column; gap: 10px">
<h3 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: 24px; line-height: 1.3">{{{{ p.title }}}}</h3>
<p style="margin: 0; color: #C9BCC1; font-size: 16px; line-height: 1.75">{{{{ p.body }}}}</p>
</div>
</article>
</sc-for>
<sc-if value="{{{{ empty }}}}" hint-placeholder-val="{{{{ false }}}}">
<p style="margin: 0; padding: 32px 0; color: #A99BA1">Todavía no hay entradas en esta categoría.</p>
</sc-if>
</div>
</div>
</section>

<section style="border-top: 1px solid #1E171B; background: #0C090B">
<div style="max-width: 1240px; margin: 0 auto; padding: 72px 32px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
<div style="display: flex; flex-direction: column; gap: 8px; max-width: 560px">
<h2 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: 28px">No te pierdas nada</h2>
<p style="margin: 0; color: #A99BA1; line-height: 1.7">Suscríbete y recibe cada noticia y cada beta antes que nadie.</p>
</div>
<a href="Main.dc.html" style="text-decoration: none; background: {{{{accent}}}}; color: #FFFFFF; padding: 17px 34px; border-radius: 2px; font-weight: 600; font-size: 13px; letter-spacing: 0.18em; text-transform: uppercase">Suscribirme</a>
</div>
</section>'''
news_logic='''class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { cat: 'Todas' };
  }
  renderVals() {
    const accent = this.props.accent ?? '#C8234F';
    const all = [
      { tag: 'Juegos', date: '25 nov 2026', title: 'CRUXIAPOLIS ahora es CRUXIAPOLIK', body: 'Nuestro juego de gran estrategia estrena nombre y emblema: una cruz coronada en oro dentro de un doble círculo, más sobria y con más carácter.' },
      { tag: 'Devlog', date: '25 nov 2026', title: 'Así va CRUXIAPOLIK', body: 'Estamos centrados en el modo un jugador: diplomacia, árbol tecnológico, recursos y ejércitos, en una partida sin límite de turnos. La versión online con servidores propios llegará más adelante.' },
      { tag: 'Estudio', date: '25 nov 2026', title: 'Nace SUCUBO GAMES STUDIOS', body: 'Abrimos nuestra web oficial. Aquí iremos contando cómo hacemos nuestros juegos, paso a paso, y aquí encontrarás primero cada anuncio.' }
    ];
    const cats = ['Todas', 'Estudio', 'Juegos', 'Devlog'];
    const cat = this.state.cat;
    const posts = cat === 'Todas' ? all : all.filter((p) => p.tag === cat);
    const base = 'min-height: 44px; padding: 0 18px; border-radius: 2px; font-family: inherit; font-size: 12px; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; cursor: pointer; ';
    const filters = cats.map((c) => ({
      label: c,
      pressed: c === cat ? 'true' : 'false',
      style: base + (c === cat ? 'background: ' + accent + '; color: #FFFFFF; border: 1px solid ' + accent : 'background: transparent; color: #C9BCC1; border: 1px solid #3A2C33'),
      pick: () => this.setState({ cat: c })
    }));
    return { accent, posts, filters, empty: posts.length === 0 };
  }
}'''
props='{"accent":{"editor":"color","default":"#C8234F","options":["#C8234F","#8E2BD1","#D6452B","#B8923F"]},"$preview":{"width":1440,"height":2300}}'
open(P+'Noticias.dc.html','w',encoding='utf-8').write(page('Noticias · SUCUBO GAMES STUDIOS','noticias',news_content,props,news_logic))

# ---------------- CONTACTO ----------------
FIELD='width: 100%; box-sizing: border-box; min-height: 52px; padding: 14px 18px; border: 1px solid #3A2C33; border-radius: 2px; background: #0E0B0D; color: #F4EEF0; font-size: 16px; font-family: inherit'
LABEL='font-size: 12px; font-weight: 600; letter-spacing: 0.2em; text-transform: uppercase; color: #C9BCC1'
def motive(icon,title,text):
    return f'''<div style="border: 1px solid #241B20; background: #0E0B0D; padding: 32px; display: flex; flex-direction: column; gap: 12px">
{icon}
<h3 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: 22px">{title}</h3>
<p style="margin: 0; color: #A99BA1; line-height: 1.7">{text}</p>
</div>'''
ic=lambda d: f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#D9B26A" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
contact_content=f'''<section style="border-bottom: 1px solid #1E171B; background: radial-gradient(ellipse 55% 70% at 50% 0%, #220A13 0%, #09070A 70%)">
<div style="max-width: 1240px; margin: 0 auto; padding: 88px 32px 72px; display: flex; flex-direction: column; gap: 20px">
<p style="{EYEBROW}">Contacto</p>
<h1 style="{H1}">Hablemos</h1>
<p style="margin: 0; max-width: 620px; font-size: 18px; line-height: 1.7; color: #C9BCC1">Prensa, colaboraciones o simplemente ganas de contarnos qué te parecen nuestros juegos: te leemos.</p>
</div>
</section>

<section>
<div style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 24px">
{motive(ic('<path d="M4 5h16v12H8l-4 3z"></path><path d="M8 9h8M8 13h5"></path>'),'Prensa','Notas de prensa, entrevistas y material gráfico de nuestros juegos.')}
{motive(ic('<path d="M8 12l3 3 5-6"></path><circle cx="12" cy="12" r="9"></circle>'),'Colaboraciones','Artistas, músicos, creadores de contenido y estudios con ganas de hacer algo juntos.')}
{motive(ic('<circle cx="9" cy="8" r="3"></circle><circle cx="17" cy="9" r="2.5"></circle><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 14.5c3 0 6 1.8 6 5"></path>'),'Jugadores','Ideas, opiniones y errores que encuentres. La comunidad da forma a nuestros juegos.')}
</div>
</section>

<section>
<div style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 112px; display: flex; flex-wrap: wrap; gap: 56px">
<div style="flex: 1 1 560px; min-width: 0; border: 1px solid #241B20; background: #0C090B; padding: 40px; box-sizing: border-box">
<sc-if value="{{{{ sent }}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="display: flex; flex-direction: column; gap: 12px; padding: 24px 0">
<h2 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: 28px; color: #D9B26A">Mensaje recibido</h2>
<p style="margin: 0; color: #C9BCC1; line-height: 1.7">Gracias por escribirnos. Te responderemos lo antes posible.</p>
<button type="button" onClick="{{{{ reset }}}}" style="align-self: flex-start; margin-top: 8px; min-height: 44px; padding: 0 22px; border: 1px solid #3A2C33; border-radius: 2px; background: transparent; color: #F4EEF0; font-family: inherit; font-size: 12px; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; cursor: pointer">Enviar otro mensaje</button>
</div>
</sc-if>
<sc-if value="{{{{ notSent }}}}" hint-placeholder-val="{{{{ true }}}}">
<form onSubmit="{{{{ submit }}}}" style="display: flex; flex-direction: column; gap: 22px">
<h2 style="margin: 0; font-family: Cinzel, serif; font-weight: 500; font-size: 28px">Escríbenos</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 22px">
<div style="display: flex; flex-direction: column; gap: 8px"><label for="ct-name" style="{LABEL}">Nombre</label><input id="ct-name" type="text" required="" autocomplete="name" style="{FIELD}"></div>
<div style="display: flex; flex-direction: column; gap: 8px"><label for="ct-email" style="{LABEL}">Correo electrónico</label><input id="ct-email" type="email" required="" autocomplete="email" style="{FIELD}"></div>
</div>
<div style="display: flex; flex-direction: column; gap: 8px"><label for="ct-topic" style="{LABEL}">Motivo</label>
<select id="ct-topic" style="{FIELD}"><option>Prensa</option><option>Colaboración</option><option>Opinión de jugador</option><option>Otro</option></select></div>
<div style="display: flex; flex-direction: column; gap: 8px"><label for="ct-msg" style="{LABEL}">Mensaje</label><textarea id="ct-msg" required="" rows="6" style="{FIELD}; resize: vertical"></textarea></div>
<button type="submit" style="align-self: flex-start; min-height: 52px; padding: 0 34px; border: 0; border-radius: 2px; background: {{{{accent}}}}; color: #FFFFFF; font-family: inherit; font-size: 13px; font-weight: 600; letter-spacing: 0.18em; text-transform: uppercase; cursor: pointer">Enviar mensaje</button>
</form>
</sc-if>
</div>
<aside style="flex: 1 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 10px">
<span style="{LABEL}; color: #D9B26A">Correo</span>
<span style="font-size: 18px">[correo del estudio]</span>
</div>
<div style="display: flex; flex-direction: column; gap: 14px">
<span style="{LABEL}; color: #D9B26A">Síguenos</span>
<span style="display: flex; justify-content: space-between; gap: 12px; border-bottom: 1px solid #241B20; padding-bottom: 12px"><span>Discord</span><span style="color: #8E8087">[enlace]</span></span>
<span style="display: flex; justify-content: space-between; gap: 12px; border-bottom: 1px solid #241B20; padding-bottom: 12px"><span>YouTube</span><span style="color: #8E8087">[enlace]</span></span>
<span style="display: flex; justify-content: space-between; gap: 12px; border-bottom: 1px solid #241B20; padding-bottom: 12px"><span>TikTok</span><span style="color: #8E8087">[enlace]</span></span>
<span style="display: flex; justify-content: space-between; gap: 12px; border-bottom: 1px solid #241B20; padding-bottom: 12px"><span>Instagram</span><span style="color: #8E8087">[enlace]</span></span>
</div>
<div style="display: flex; flex-direction: column; gap: 14px">
<span style="{LABEL}; color: #D9B26A">Kit de prensa</span>
<p style="margin: 0; color: #A99BA1; line-height: 1.7">Logos oficiales en alta resolución con fondo transparente.</p>
<div style="display: flex; flex-wrap: wrap; gap: 16px">
<a href="{SUC}" target="_blank" rel="noopener" style="text-decoration: none; display: flex; align-items: center; gap: 12px; border: 1px solid #241B20; padding: 10px 16px 10px 10px"><img src="{SUC}" alt="" style="width: 44px; height: 44px; object-fit: contain"><span style="font-size: 14px">Logo del estudio</span></a>
<a href="{CXK}" target="_blank" rel="noopener" style="text-decoration: none; display: flex; align-items: center; gap: 12px; border: 1px solid #241B20; padding: 10px 16px 10px 10px"><img src="{CXK}" alt="" style="width: 44px; height: 44px; object-fit: contain"><span style="font-size: 14px">Logo de CRUXIAPOLIK</span></a>
</div>
</div>
</aside>
</div>
</section>'''
contact_logic='''class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { sent: false };
  }
  renderVals() {
    return {
      accent: this.props.accent ?? '#C8234F',
      sent: this.state.sent,
      notSent: !this.state.sent,
      submit: (e) => { if (e && e.preventDefault) e.preventDefault(); this.setState({ sent: true }); },
      reset: () => this.setState({ sent: false })
    };
  }
}'''
props2='{"accent":{"editor":"color","default":"#C8234F","options":["#C8234F","#8E2BD1","#D6452B","#B8923F"]},"$preview":{"width":1440,"height":2200}}'
open(P+'Contacto.dc.html','w',encoding='utf-8').write(page('Contacto · SUCUBO GAMES STUDIOS','contacto',contact_content,props2,contact_logic))
print('built')
