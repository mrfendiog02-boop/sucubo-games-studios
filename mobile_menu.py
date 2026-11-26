import re, sys
sys.path.insert(0,'/home/claude/site')
P='/mnt/user-data/outputs/artifacts/98bea9a6-7e3b-43ee-98f2-93f1588dc01a/project/'
CSS='.sg-burger{display:none}\n.sg-mob{display:none}\n@media (max-width:820px){.sg-links{display:none!important}.sg-burger{display:flex!important}.sg-mob{display:flex}}\n'
for name in ['Main','Cruxiapolis','Noticias','Contacto']:
    p=P+name+'.dc.html'; s=open(p,encoding='utf-8').read()
    if 'sg-burger' in s: continue
    # css
    s=s.replace('</style>\n</helmet>',CSS+'</style>\n</helmet>',1)
    # header: mark links container, add burger + mobile panel
    a=s.index('<header '); b=s.index('</header>',a)
    hdr=s[a:b]
    links_open='<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 30px; font-size: 13px; font-weight: 500; letter-spacing: 0.16em; text-transform: uppercase">'
    assert links_open in hdr, name
    hdr=hdr.replace(links_open,'<div class="sg-links" style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 30px; font-size: 13px; font-weight: 500; letter-spacing: 0.16em; text-transform: uppercase">')
    # extract link anchors for mobile panel
    li=hdr.index('class="sg-links"'); inner=hdr[hdr.index('>',li)+1:hdr.rindex('</div>')]
    anchors=re.findall(r'<a [^>]*>[^<]*</a>',inner)
    mob=[]
    for an in anchors:
        an=re.sub(r'style="[^"]*"','style="text-decoration: none; display: block; padding: 16px 0; border-bottom: 1px solid #1E171B"',an,1) if 'Suscribirse' not in an else re.sub(r'style="[^"]*"','style="text-decoration: none; display: block; margin-top: 20px; padding: 16px 0; text-align: center; border: 1px solid #D9B26A; color: #D9B26A"',an,1)
        mob.append(an)
    burger='''<button type="button" class="sg-burger" onClick="{{ toggleMenu }}" aria-expanded="{{ menuExpanded }}" aria-label="Abrir menú" style="width: 48px; height: 48px; align-items: center; justify-content: center; border: 1px solid #3A2C33; border-radius: 2px; background: transparent; color: #F4EEF0; cursor: pointer"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"></path></svg></button>
'''
    # insert burger before closing </nav>
    ni=hdr.rindex('</nav>'); hdr=hdr[:ni]+burger+hdr[ni:]
    panel='''<sc-if value="{{ menuOpen }}" hint-placeholder-val="{{ false }}">
<div class="sg-mob" style="flex-direction: column; padding: 0 32px 24px; font-size: 14px; font-weight: 500; letter-spacing: 0.16em; text-transform: uppercase">
'''+'\n'.join(mob)+'''
</div>
</sc-if>
'''
    hdr=hdr+panel
    s=s[:a]+hdr+s[b:]
    # logic
    s=re.sub(r'this\.state = \{ ',"this.state = { menu: false, ",s,1)
    s=s.replace('    return {','    return {\n      menuOpen: !!this.state.menu,\n      menuExpanded: this.state.menu ? \'true\' : \'false\',\n      toggleMenu: () => this.setState({ menu: !this.state.menu }),',1)
    open(p,'w',encoding='utf-8').write(s)
    print(name,'ok',len(mob))
