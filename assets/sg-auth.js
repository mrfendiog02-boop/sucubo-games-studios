/* SUCUBO GAMES STUDIOS · cuentas de jugador (registro e inicio de sesión con Supabase) */
(function () {
  'use strict';
  const cfg = window.SG_CONFIG || {};
  const READY = !!(cfg.supabaseUrl && cfg.supabaseAnonKey);
  let sb = null;
  let user = null;
  let mode = 'login'; // login | register | reset
  let busy = false;

  const css = `
  .sga-back{position:fixed;inset:0;z-index:1000;display:none;align-items:center;justify-content:center;padding:20px;box-sizing:border-box;background:rgba(5,3,6,.78);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
  .sga-back.on{display:flex;animation:sgaFade .25s ease}
  @keyframes sgaFade{from{opacity:0}to{opacity:1}}
  .sga{position:relative;width:100%;max-width:440px;max-height:calc(100vh - 40px);overflow:auto;box-sizing:border-box;padding:40px 36px 32px;background:radial-gradient(ellipse 80% 60% at 50% 0%,#2A0C17 0%,#0E0B0D 70%);border:1px solid #3A2C33;box-shadow:0 40px 120px rgba(0,0,0,.7),0 0 0 1px rgba(217,178,106,.06);color:#F4EEF0;font-family:Inter,system-ui,sans-serif;animation:sgaUp .35s cubic-bezier(.2,.8,.2,1)}
  @keyframes sgaUp{from{transform:translateY(16px);opacity:0}to{transform:none;opacity:1}}
  .sga h2{margin:0;font-family:Cinzel,serif;font-weight:500;font-size:28px;letter-spacing:.04em;text-align:center}
  .sga .sga-sub{margin:10px 0 26px;text-align:center;color:#A99BA1;font-size:14px;line-height:1.6}
  .sga .sga-orn{display:flex;justify-content:center;margin-bottom:14px}
  .sga-tabs{display:grid;grid-template-columns:1fr 1fr;margin-bottom:24px;border:1px solid #3A2C33}
  .sga-tabs button{padding:12px;border:0;background:transparent;color:#A99BA1;font:600 12px Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;cursor:pointer}
  .sga-tabs button[aria-pressed="true"]{background:#C8234F;color:#fff}
  .sga label{display:block;margin:0 0 6px;font-size:11px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#C9BCC1}
  .sga input[type=text],.sga input[type=email],.sga input[type=password]{display:block;width:100%;box-sizing:border-box;height:50px;margin:0 0 16px;padding:0 16px;border:1px solid #3A2C33;background:#0A0809;color:#F4EEF0;font:16px Inter,sans-serif;border-radius:0}
  .sga input:focus{outline:2px solid #D9B26A;outline-offset:1px}
  .sga .sga-check{display:flex;gap:10px;align-items:flex-start;margin:4px 0 18px;font-size:13px;line-height:1.5;color:#C9BCC1;text-transform:none;letter-spacing:0;font-weight:400}
  .sga .sga-check input{margin-top:3px;accent-color:#C8234F}
  .sga-go{position:relative;width:100%;height:54px;border:0;background:#C8234F;color:#fff;font:600 13px Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;cursor:pointer;transition:background .3s}
  .sga-go:hover{background:#E0285A}.sga-go:disabled{opacity:.6;cursor:wait}
  .sga-link{background:none;border:0;padding:0;color:#D9B26A;font:inherit;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
  .sga-foot{margin-top:18px;text-align:center;font-size:13px;color:#A99BA1}
  .sga-msg{margin:0 0 16px;padding:12px 14px;font-size:14px;line-height:1.5;border:1px solid #5A3A46;background:rgba(200,35,79,.1);color:#FFC2D1}
  .sga-msg.ok{border-color:#3C6E4E;background:rgba(35,165,90,.1);color:#B9F3CF}
  .sga-x{position:absolute;top:14px;right:14px;width:40px;height:40px;border-radius:50%;border:1px solid #3A2C33;background:transparent;color:#F4EEF0;font-size:20px;cursor:pointer}
  .sga-x:hover{border-color:#D9B26A;color:#D9B26A}
  .sga-me{display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
  .sga-av{width:84px;height:84px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,#3A1220 0%,#140A0F 75%);border:1px solid #D9B26A;font:500 30px Cinzel,serif;color:#D9B26A;margin-bottom:6px}
  .sga-row{display:flex;flex-direction:column;gap:10px;width:100%;margin-top:18px}
  .sga-ghost{display:block;width:100%;height:50px;border:1px solid #3A2C33;background:transparent;color:#F4EEF0;font:600 12px Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;cursor:pointer;text-decoration:none;line-height:50px;text-align:center;box-sizing:border-box}
  .sga-ghost:hover{border-color:#D9B26A;color:#D9B26A}
  `;

  const heart = '<svg width="44" height="24" viewBox="0 0 48 26" aria-hidden="true"><path d="M17.5 10.5C14.2 7.6 13 4.4 14.6 1.2 10.8 3 9.8 7.4 12.6 11.4Z" fill="#D9B26A"/><path d="M30.5 10.5C33.8 7.6 35 4.4 33.4 1.2 37.2 3 38.2 7.4 35.4 11.4Z" fill="#D9B26A"/><path d="M24 25C16.5 19.8 12 15.6 12 11.4 12 8.6 14.2 6.6 16.9 6.6 19.6 6.6 21.8 8.3 24 10.6 26.2 8.3 28.4 6.6 31.1 6.6 33.8 6.6 36 8.6 36 11.4 36 15.6 31.5 19.8 24 25Z" fill="#C8234F" stroke="#D9B26A" stroke-width=".8"/></svg>';

  const esc = (t) => String(t == null ? '' : t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const nameOf = (u) => (u && ((u.user_metadata && u.user_metadata.username) || (u.email || '').split('@')[0])) || '';

  let back, box, lastFocus;

  function build() {
    const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    back = document.createElement('div'); back.className = 'sga-back';
    back.innerHTML = '<div class="sga" role="dialog" aria-modal="true" aria-labelledby="sga-t"></div>';
    box = back.firstChild;
    back.addEventListener('mousedown', (e) => { if (e.target === back) close(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && back.classList.contains('on')) close(); });
    document.body.appendChild(back);
  }

  function msg(text, ok) { return text ? `<p class="sga-msg${ok ? ' ok' : ''}" role="status">${esc(text)}</p>` : ''; }

  function render(note, ok) {
    let h = '<button type="button" class="sga-x" data-a="close" aria-label="Cerrar">×</button><div class="sga-orn">' + heart + '</div>';
    if (!READY) {
      h += '<h2 id="sga-t">Cuentas de jugador</h2><p class="sga-sub">Muy pronto podrás crear tu cuenta de SUCUBO GAMES STUDIOS y guardar tus partidas. ¡Estamos dando los últimos retoques!</p><button type="button" class="sga-go" data-a="close">Entendido</button>';
    } else if (user) {
      const n = nameOf(user);
      h += `<div class="sga-me"><span class="sga-av" aria-hidden="true">${esc(n.slice(0, 2).toUpperCase())}</span><h2 id="sga-t">Hola, ${esc(n)}</h2><p class="sga-sub" style="margin:0">${esc(user.email)}</p>${msg(note, ok)}
        <div class="sga-row"><a class="sga-go" style="display:block;line-height:54px;text-align:center;text-decoration:none" href="jugar/cruxiapolik/">Jugar CRUXIAPOLIK</a><button type="button" class="sga-ghost" data-a="logout">Cerrar sesión</button></div></div>`;
    } else if (mode === 'reset') {
      h += `<h2 id="sga-t">Recuperar contraseña</h2><p class="sga-sub">Te enviaremos un enlace para crear una nueva.</p>${msg(note, ok)}
        <form data-f="reset" novalidate><label for="sga-e">Correo electrónico</label><input id="sga-e" type="email" autocomplete="email" required>
        <button class="sga-go" type="submit" ${busy ? 'disabled' : ''}>Enviar enlace</button></form>
        <p class="sga-foot"><button type="button" class="sga-link" data-a="login">Volver a iniciar sesión</button></p>`;
    } else {
      const reg = mode === 'register';
      h += `<h2 id="sga-t">${reg ? 'Únete a SUCUBO' : 'Bienvenido de vuelta'}</h2><p class="sga-sub">${reg ? 'Crea tu cuenta de jugador gratis.' : 'Entra con tu cuenta de jugador.'}</p>
        <div class="sga-tabs" role="group" aria-label="Tipo de acceso"><button type="button" data-a="login" aria-pressed="${!reg}">Entrar</button><button type="button" data-a="register" aria-pressed="${reg}">Crear cuenta</button></div>
        ${msg(note, ok)}
        <form data-f="${reg ? 'register' : 'login'}" novalidate>
        ${reg ? '<label for="sga-u">Nombre de jugador</label><input id="sga-u" type="text" autocomplete="nickname" maxlength="24" required>' : ''}
        <label for="sga-e">Correo electrónico</label><input id="sga-e" type="email" autocomplete="email" required>
        <label for="sga-p">Contraseña</label><input id="sga-p" type="password" autocomplete="${reg ? 'new-password' : 'current-password'}" minlength="8" required>
        ${reg ? '<label class="sga-check"><input id="sga-a" type="checkbox"> Tengo 18 años o más y acepto las normas de la comunidad.</label>' : ''}
        <button class="sga-go" type="submit" ${busy ? 'disabled' : ''}>${reg ? 'Crear cuenta' : 'Entrar'}</button></form>
        ${reg ? '' : '<p class="sga-foot"><button type="button" class="sga-link" data-a="reset">¿Olvidaste tu contraseña?</button></p>'}`;
    }
    box.innerHTML = h;
    box.querySelectorAll('[data-a]').forEach((b) => b.addEventListener('click', () => act(b.dataset.a)));
    const f = box.querySelector('form'); if (f) f.addEventListener('submit', submit);
    const first = box.querySelector('input'); if (first) setTimeout(() => first.focus(), 30);
  }

  function act(a) {
    if (a === 'close') return close();
    if (a === 'logout') { sb.auth.signOut().then(() => { user = null; mode = 'login'; sync(); render('Has cerrado sesión.', true); }); return; }
    mode = a; render();
  }

  async function submit(e) {
    e.preventDefault();
    if (busy) return;
    const v = (id) => (box.querySelector('#' + id) || {}).value || '';
    const email = v('sga-e').trim(), pass = v('sga-p'), uname = v('sga-u').trim();
    const kind = e.target.dataset.f;
    if (!/^\S+@\S+\.\S+$/.test(email)) return render('Escribe un correo válido.');
    if (kind !== 'reset' && pass.length < 8) return render('La contraseña debe tener al menos 8 caracteres.');
    if (kind === 'register') {
      if (uname.length < 3) return render('El nombre de jugador debe tener al menos 3 caracteres.');
      if (!box.querySelector('#sga-a').checked) return render('Debes confirmar que tienes 18 años o más.');
    }
    busy = true; render();
    try {
      if (kind === 'login') {
        const { error } = await sb.auth.signInWithPassword({ email, password: pass });
        if (error) throw error;
        busy = false; close();
        return;
      }
      if (kind === 'register') {
        const { data, error } = await sb.auth.signUp({ email, password: pass, options: { data: { username: uname }, emailRedirectTo: location.origin + location.pathname } });
        if (error) throw error;
        busy = false;
        if (data.session) { close(); return; }
        mode = 'login'; render('¡Cuenta creada! Revisa tu correo y confirma tu cuenta para poder entrar.', true);
        return;
      }
      const { error } = await sb.auth.resetPasswordForEmail(email, { redirectTo: location.origin + location.pathname });
      if (error) throw error;
      busy = false; render('Si el correo está registrado, te llegará un enlace en unos minutos.', true);
    } catch (err) {
      busy = false;
      const m = String((err && err.message) || err);
      const t = /Invalid login/i.test(m) ? 'Correo o contraseña incorrectos.'
        : /not confirmed/i.test(m) ? 'Tu correo aún no está confirmado: revisa tu bandeja de entrada.'
        : /already registered|already exists/i.test(m) ? 'Ese correo ya tiene una cuenta. Prueba a entrar.'
        : /rate limit|too many/i.test(m) ? 'Demasiados intentos. Espera un momento y vuelve a probar.'
        : 'No se pudo completar: ' + m;
      render(t);
    }
  }

  function open() { lastFocus = document.activeElement; if (!user && mode === 'reset') mode = 'login'; render(); back.classList.add('on'); }
  function close() { back.classList.remove('on'); if (lastFocus && lastFocus.focus) lastFocus.focus(); }

  function sync() {
    const label = user ? nameOf(user) : 'Entrar';
    if (window.SGSetProps) window.SGSetProps({ authLabel: label });
  }

  window.SGAuth = { open, close, get user() { return user; } };

  async function init() {
    build();
    if (!READY) return;
    try {
      const mod = await import('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm');
      sb = mod.createClient(cfg.supabaseUrl, cfg.supabaseAnonKey, { auth: { persistSession: true, detectSessionInUrl: true } });
      const { data } = await sb.auth.getSession();
      user = data.session ? data.session.user : null; sync();
      sb.auth.onAuthStateChange((ev, session) => {
        user = session ? session.user : null; sync();
        if (ev === 'PASSWORD_RECOVERY') { const np = prompt('Escribe tu nueva contraseña (mínimo 8 caracteres):'); if (np && np.length >= 8) sb.auth.updateUser({ password: np }); }
        if (back.classList.contains('on')) render();
      });
    } catch (e) { /* sin conexión con el servicio de cuentas: el botón muestra el aviso */ }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
