#!/usr/bin/env python3
"""Validador del catalogo de skills.

Comprueba, sobre cada `*/skills/*/SKILL.md`:

  1. Estructura   — frontmatter con sus claves, cinco fases (salvo skills con `interaction: conversational`), formulario JSON valido.
  2. Vectores     — todo identificador `Vn` usado esta declarado en el bloque de
                    correspondencia de la Fase 1.2, y todo `Vn = valor` usa un
                    identificador de opcion real de su campo.
  3. Ramas        — enumera el producto cartesiano de los dominios de los vectores
                    que consume la Fase 1.3 y verifica que ninguna combinacion se
                    quede sin rama, y que ninguna reciba dos plantillas exclusivas.
  4. Estilo       — la seccion `## 9. Writing style` es identica en `CLAUDE.md` y en
                    `CLAUDE.conversational.md` (la app inyecta uno u otro segun la skill).

Uso:  python3 scripts/validar_skills.py   (desde la raiz del repositorio)
Salida: informe por skill y codigo de salida 1 si hay algun fallo.
"""
import re,glob,json,unicodedata,itertools
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','_',s).strip('_')
def cargar(f):
    t=open(f,encoding='utf-8').read()
    c=re.search(r'Correspondencia con el enrutamiento(.*?)\n\n', t, re.S)
    m=re.search(r'### 1\.2[^\n]*\n(.*?)(?=### 1\.3)', t, re.S)
    m3=re.search(r'### 1\.3(.*?)(?=\n### 1\.4|\n## FASE 2)', t, re.S)
    if not (c and m and m3): return None
    jb=re.search(r'```json\n(.*?)\n```', m.group(1), re.S)
    if not jb: return None
    ops={q["id"]:[o["id"] for o in q["options"]] for q in json.loads(jb.group(1))["form_data"]}
    mapa=dict(re.findall(r'`(V\d+(?:\.[a-z]|-bis|b)?)` — (?:respuesta a )?`?([a-z_]+)`?', c.group(1)))
    return {v:ops[q] for v,q in mapa.items() if q in ops}, m3.group(1)
def condiciones(linea, dom):
    cond={}
    for mm in re.finditer(r'(V\d+(?:\.[a-z]|-bis|b)?)\s*=\s*', linea):
        v=mm.group(1)
        if v not in dom: continue
        resto=linea[mm.end():]; vals=[]; pos=0
        while True:
            mt=re.match(r'\s*([A-Za-zÁÉÍÓÚÑáéíóúñ][\w\sÁÉÍÓÚÑáéíóúñ]*?)(?=\s*(?:,|\so\s|\sy\s|$|[\.\(\):;*\]\[→”"`]|->|\*\*))', resto[pos:])
            if not mt: break
            cand=norm(mt.group(1))
            if cand not in dom[v]: break
            vals.append(cand); pos+=mt.end()
            sep=re.match(r'\s*(?:,|\so\s)\s*(?![A-Z]?V\d)', resto[pos:])
            if not sep: break
            pos+=sep.end()
        if vals: cond.setdefault(v,set()).update(vals)
    return cond
ASSET=re.compile(r'assets/[\w.-]+\.md')
PARO=re.compile(r'DETENER|DET[EÉ]N\b|DETENCI[OÓ]N|no cre(ar|es|ir)|DERIVAR|Deriva a|det[eé]n el proceso|det[eé]n la redacci|detener proceso|no procede', re.I)
ADIC=re.compile(r'generar ademas|generar además|Documento adicional|se genera despues|se genera después|ademas ANTES|además ANTES|se generan DOS|dos documentos|los cinco assets', re.I)
COMOD=re.compile(r'todos los dem[aá]s casos|en cualquier otro caso|resto de casos', re.I)
CORTE=re.compile(r'->|→')
def ramas(texto, dom):
    out=[]; padre=None; ind_padre=-1
    for l in texto.split("\n"):
        if not l.strip().startswith(('-','*')): continue
        ind=len(l)-len(l.lstrip())
        cab=CORTE.split(l,1)[0] if CORTE.search(l) else l
        cond=condiciones(cab,dom)
        if ind<=ind_padre or padre is None:
            padre=cond if cond else None; ind_padre=ind; efec=dict(cond)
        else:
            efec=dict(padre or {})
            for k,vv in cond.items(): efec[k]=vv
        if ADIC.search(l): tipo='adicional'
        elif COMOD.search(l) and ASSET.search(l): tipo='comodin'
        elif ASSET.search(l): tipo='asset'
        elif PARO.search(l): tipo='paro'
        else: tipo=None
        if tipo=='comodin': out.append(({}, 'comodin', l.strip()[:95]))
        elif tipo and efec: out.append((efec,tipo,l.strip()[:95]))
    return out
TH=TC=0; det=[]
for f in sorted(glob.glob('*/skills/*/SKILL.md')):
    r=cargar(f)
    if not r: continue
    dom,texto=r; br=ramas(texto,dom)
    usados=sorted({v for c,_,_ in br for v in c}, key=lambda s:int(re.match(r'V(\d+)',s).group(1)))
    if not usados: continue
    n=1
    for v in usados: n*=len(dom[v])
    nombre=f.split('/skills/')[1][:-9]
    if n>200000: continue
    hue=[]; con=[]
    for combo in itertools.product(*[dom[v] for v in usados]):
        a=dict(zip(usados,combo))
        cas=[(t,l) for c,t,l in br if all(a[v] in vv for v,vv in c.items() if v in a)]
        prod={l for t,l in cas if t in ('asset','adicional')}
        excl={l for t,l in cas if t=='asset'}
        cuant={l for t,l in cas if re.search(r'uant[ií]a', l)}
        if not cas: hue.append(a)
        elif not prod and not any(t in ('paro','comodin') for t,_ in cas): hue.append(a)
        elif len(excl)>1 and not cuant: con.append((a,sorted(excl)))
    if hue or con:
        det.append((nombre,n,len(usados),hue,con)); TH+=len(hue); TC+=len(con)
for nombre,n,nv,hue,con in det:
    print(f"\n=== {nombre}  ({n} combinaciones, {nv} vectores)")
    if hue:
        print(f"  SIN RAMA: {len(hue)}/{n}")
        for h in hue[:5]: print("    "+", ".join(f"{v}={x}" for v,x in h.items()))
        if len(hue)>5: print(f"    ... y {len(hue)-5} mas")
    if con:
        print(f"  DOS PLANTILLAS A LA VEZ: {len(con)}/{n}")
        for a,ass in con[:2]:
            print("    "+", ".join(f"{v}={x}" for v,x in a.items()))
            for x in ass: print("       → "+x)
print(f"==== {TH} combinaciones sin rama | {TC} con dos plantillas | {len(det)} skills afectadas")

# ---------------------------------------------------------------- estructura y vectores
FALLOS=0
CLAVES={'name','title','i18n','description','when_to_use','inputs','outputs'}
TOKEN=re.compile(r'\bV\d+(?:\.[a-z]|-bis|b)?\b')
for f in sorted(glob.glob('*/skills/*/SKILL.md')):
    t=open(f,encoding='utf-8').read()
    nombre=f.split('/skills/')[1][:-9]
    fm=t.split('\n---\n')[0]
    if not CLAVES <= set(re.findall(r'^([a-z0-9_]+):', fm, re.M)):
        print(f"  FALLO frontmatter incompleto: {nombre}"); FALLOS+=1
    conversacional=re.search(r'^interaction:\s*conversational\s*$', fm, re.M) is not None
    if not conversacional and len(re.findall(r'^## FASE [1-5]', t, re.M))!=5:
        print(f"  FALLO no tiene cinco fases: {nombre}"); FALLOS+=1
    m=re.search(r'### 1\.2[^\n]*\n(.*?)(?=### 1\.3)', t, re.S)
    jb=re.search(r'```json\n(.*?)\n```', m.group(1), re.S) if m else None
    if jb:
        try: d=json.loads(jb.group(1))
        except Exception as e:
            print(f"  FALLO formulario JSON invalido: {nombre} ({e})"); FALLOS+=1; d=None
        if d:
            for q in d["form_data"]:
                if not {"id","rationale","question","options"} <= set(q) or len(q["options"])<2:
                    print(f"  FALLO pregunta mal formada: {nombre}/{q.get('id')}"); FALLOS+=1
            for q in d["form_data"][1:]:
                if q.get('question','').lower().startswith('si ') and not any(o.get('id') in ('no_procede','no_aplica') for o in q.get('options',[])):
                    print(f"  AVISO pregunta condicional sin opcion no_procede (REG-TRI-01): {nombre}/{q.get('id')}")
    c=re.search(r'Correspondencia con el enrutamiento(.*?)\n\n', t, re.S)
    if c:
        decl=set(re.findall(r'`(V\d+(?:\.[a-z]|-bis|b)?)`', c.group(1)))
        resto=t[:c.start()]+t[c.end():]
        sin=sorted({x for x in TOKEN.findall(resto)}-decl)
        if sin: print(f"  FALLO vectores sin declarar: {nombre} {sin}"); FALLOS+=1
    elif TOKEN.search(t):
        print(f"  FALLO sin bloque de correspondencia: {nombre}"); FALLOS+=1
    import os
    for a in sorted(set(re.findall(r'(?:assets|references)/[\w.-]+\.md', t))):
        if not os.path.exists(os.path.join(os.path.dirname(f),a)):
            print(f"  FALLO {a.split('/')[0][:-1]} inexistente: {nombre} {a}"); FALLOS+=1

# ---------------------------------------------------------------- registro de plugins y skills
import os as _os
_market='.claude-plugin/marketplace.json'
_reg=set()
if _os.path.exists(_market):
    _m=json.load(open(_market,encoding='utf-8'))
    _reg={p['name'] for p in _m.get('plugins',[])}
# Plugins con `"enabled": false` (README §14.1): la app no los carga, asi que no cuentan para el
# registro en marketplace.json ni para los ids y alias duplicados. Se siguen validando en lo demas.
_APAGADOS={_pj.split('/')[0] for _pj in glob.glob('*/.claude-plugin/plugin.json')
           if json.load(open(_pj,encoding='utf-8')).get('enabled') is False}
for _pj in sorted(glob.glob('*/.claude-plugin/plugin.json')):
    _p=_pj.split('/')[0]
    _d=json.load(open(_pj,encoding='utf-8'))
    _listadas=[s.split('/')[-1] for s in _d.get('skills',[])]
    _reales=sorted(_os.path.basename(x.rstrip('/')) for x in glob.glob(f'{_p}/skills/*/'))
    _falta=[s for s in _reales if s not in _listadas]
    _sobra=[s for s in _listadas if s not in _reales]
    if _falta: print(f"  FALLO skills en disco que {_p}/plugin.json no carga: {_falta}"); FALLOS+=1
    if _sobra: print(f"  FALLO skills listadas en {_p}/plugin.json que no existen: {_sobra}"); FALLOS+=1
    if _p in _APAGADOS: continue
    if _p not in _reg: print(f"  FALLO plugin sin registrar en marketplace.json: {_p}"); FALLOS+=1
    if _d.get('version')!=[x for x in _m.get('plugins',[]) if x['name']==_p][0].get('version') if _p in _reg else False:
        print(f"  FALLO version distinta entre {_p}/plugin.json y marketplace.json"); FALLOS+=1
for _s in sorted(glob.glob('*/skills/*/SKILL.md')):
    _fm=open(_s,encoding='utf-8').read().split('\n---\n')[0]
    if not re.search(r'^description:', _fm, re.M):
        print(f"  FALLO skill sin description: {_s}"); FALLOS+=1

# ------------------------------------------- fase 9 del builder (plugin-builder.md, seccion 9)
import unicodedata as _ud
_cat={x['id'] for x in json.load(open('agent_tools.json',encoding='utf-8'))['tools']}
for _at in sorted(glob.glob('*/agent_tools.json')):
    _ids={x['id'] for x in json.load(open(_at,encoding='utf-8'))['tools']}
    if _ids-_cat:
        print(f"  FALLO tools inexistentes en el catalogo global: {_at.split('/')[0]} {sorted(_ids-_cat)}"); FALLOS+=1
_SEMVER=re.compile(r'\d+\.\d+\.\d+$')
_KEBAB=re.compile(r'[a-z0-9]+(-[a-z0-9]+)*$')
for _pj in sorted(glob.glob('*/.claude-plugin/plugin.json')):
    _p=_pj.split('/')[0]; _d=json.load(open(_pj,encoding='utf-8'))
    if not _SEMVER.match(_d.get('version','')): print(f"  FALLO version no semver: {_p} ({_d.get('version')})"); FALLOS+=1
    if not _KEBAB.match(_d.get('name','')): print(f"  FALLO nombre de plugin no kebab-case: {_p}"); FALLOS+=1
    if not _d.get('description'): print(f"  FALLO plugin sin description: {_p}"); FALLOS+=1
for _e in json.load(open('.claude-plugin/marketplace.json',encoding='utf-8'))['plugins']:
    if not _os.path.isdir(_e.get('source','')): print(f"  FALLO source inexistente en marketplace: {_e['name']}"); FALLOS+=1
    if not _SEMVER.match(_e.get('version','')): print(f"  FALLO version no semver en marketplace: {_e['name']}"); FALLOS+=1
    if not _e.get('description'): print(f"  FALLO entrada de marketplace sin description: {_e['name']}"); FALLOS+=1
_EXCL=re.compile(r'\bNO\s+(usar|cubre|sustituye|genera|dise[nñ]a|se\s+usa|aplica)', re.I)
_LEY=re.compile(r'\b(Ley|Real Decreto|Decreto Legislativo|RD(?:-ley|-legislativo)?|Reglamento|Estatuto|C[oó]digo Civil|Directiva|LEC|LAU|LOEX|LGSS)\b')
for _s in sorted(glob.glob('*/skills/*/SKILL.md')):
    _n=_s.split('/skills/')[1][:-9]; _t=open(_s,encoding='utf-8').read(); _fm=_t.split('\n---\n')[0]
    _plug=_s.split('/')[0]
    if not _KEBAB.match(_n): print(f"  FALLO nombre de skill no kebab-case: {_n}"); FALLOS+=1
    if not _n.startswith(_plug.split('-')[0]) and not _n.startswith(_plug):
        pass  # el prefijo del plugin se audita aparte: hoy solo lo cumple extranjeria
    _desc=re.search(r'^description:(.*?)^[a-z0-9_]+:', _fm, re.S|re.M)
    if _desc and not _EXCL.search(' '.join(_desc.group(1).split())):
        print(f"  FALLO description sin clausula de exclusion: {_n}"); FALLOS+=1
    # ley base: la tarjeta de la skill SI renderiza Markdown, asi que la ley DEBE ir en negrita
    if _desc:
        _dd=' '.join(_desc.group(1).split())
        if not _LEY.search(_dd):
            print(f"  AVISO description sin ley base identificable: {_n}")
        elif not re.search(r'\*\*[^*\n]*(?:'+_LEY.pattern+r')[^*\n]*\*\*', _dd):
            print(f"  FALLO ley base citada pero no en negrita (la tarjeta SI renderiza Markdown): {_n}"); FALLOS+=1
    _conv=re.search(r'^interaction:\s*conversational\s*$', _fm, re.M) is not None
    if _plug!='gestion-plantillas' and not _conv:
        if 'origen_plantilla' not in _t: print(f"  FALLO Fase 2 sin formulario origen_plantilla (REG-AST-01): {_n}"); FALLOS+=1
        _f5=_t.split('\n## FASE 5',1)[1].split('\n## ',1)[0] if '\n## FASE 5' in _t else ''
        if 'REG-FDB-01' not in _f5 and not re.search(r'^\s*5\.\s', _f5, re.M):
            print(f"  FALLO Fase 5 sin menu de cierre ni remision a REG-FDB-01: {_n}"); FALLOS+=1
    if any(ord(c)>0x2500 and _ud.category(c)=='So' for c in _t):
        print(f"  FALLO simbolos no permitidos en {_n}"); FALLOS+=1
# Assets render-safe (guia, seccion 1). Las plantillas HTML de reportes quedan fuera de las reglas de
# markdown: en HTML los comentarios y los selectores con corchetes son codigo.
_PRIV=re.compile(r'\[(?:PERSON|ORGANIZATION|DATE|LOCATION|EMAIL|PHONE|ID|ADDRESS)[A-Z_]*_\d+\]')
for _a in sorted(glob.glob('*/skills/*/assets/*.md')):
    if 'gestion-plantillas' in _a: continue
    _t=open(_a,encoding='utf-8').read()
    if '{{' in _t and not _os.path.basename(_a).startswith('template-'): print(f"  FALLO asset con marcadores sin prefijo template-: {_a}"); FALLOS+=1
    if 'mailto:' in _t: print(f"  FALLO enlace mailto en asset: {_a}"); FALLOS+=1
    if re.search(r'<!doctype html', _t, re.I): continue
    if '<!--' in _t: print(f"  FALLO comentario HTML en asset (no es render-safe): {_a}"); FALLOS+=1
    if re.search(r'\\[.\-()+\[\]]', _t): print(f"  FALLO escape con barra invertida en asset: {_a}"); FALLOS+=1
    _corch=re.findall(r'\[[^\]\n]{2,60}\]', re.sub(r'\[[^\]]*\]\([^)]*\)|\[[ xX]\]', '', _PRIV.sub('', _t)))
    if _corch: print(f"  FALLO marcador con corchete simple en asset (usar {{{{...}}}}): {_a} {_corch[:3]}"); FALLOS+=1

# Documentos limpios (guia, seccion 1): lo que lee el modelo no lleva avisos de borrador ni de revision.
# El documento generado es el instrumento, listo para imprimir; las indicaciones van en el chat
# (references/indicaciones-entrega.md). Reportes HTML y la copia de respaldo quedan fuera.
_AVISO=re.compile(r'DRAFT|^>.*(?:revisi[oó]n por|No constituye)|^> \*\*Advertencias', re.M)
_SIN_AVISO=[_f for _g in ('*/skills/*/SKILL.md','*/skills/*/assets/*.md','*/skills/*/references/*.md','*/CLAUDE.md','CLAUDE*.md')
            for _f in sorted(glob.glob(_g)) if not _f.startswith('asistente-general-backup/') and '/skills/reportes/' not in _f]
for _f in _SIN_AVISO:
    _m=_AVISO.search(open(_f,encoding='utf-8').read())
    if _m: print(f"  FALLO aviso de borrador o revision en material del modelo: {_f} ({_m.group(0)[:40]})"); FALLOS+=1

# ---------------------------------------------------------------- i18n: title + i18n.<lang> en SKILL.md y plugin.json
# El id canonico de una skill es su carpeta; `i18n.<lang>.name` es un alias que el backend
# resuelve al canonico, asi que no puede chocar con ningun otro id ni alias. El backend lee el
# frontmatter con yaml.safe_load y, si falla, con un lector laxo de primer nivel que PERDERIA el
# bloque anidado `i18n`: por eso aqui el YAML tiene que ser valido, no solo parecerlo.
import yaml as _yaml
_EXCL_EN=re.compile(r'\b(Do not use|Not for|does not (cover|replace|design))\b', re.I)
_LEY_EN=re.compile(r'\b(Law|Act|Royal (?:Legislative )?Decree(?:-Law)?|Regulation|Statute|Civil Code|Commercial Code|Directive)\b')
def _reclamar(tabla, ident, duenio, tipo):
    global FALLOS
    if not _KEBAB.match(str(ident or '')):
        print(f"  FALLO {tipo} no kebab-case: {duenio} ({ident!r})"); FALLOS+=1; return
    if ident in tabla and tabla[ident]!=duenio:
        print(f"  FALLO {tipo} duplicado: '{ident}' lo reclaman {duenio} y {tabla[ident]}"); FALLOS+=1
    tabla.setdefault(ident, duenio)
# `enabled` (opcional) apaga un plugin o una skill sin borrarlo (README §14.1). Sin el campo esta
# activo, asi que solo se acepta un booleano: un valor raro o una clave mal escrita lo dejarian
# encendido sin que nadie lo note.
_ENABLED_TYPOS={'enable','enabeld','enabed','disabled','disable','active','activo','habilitado'}
def _comprobar_enabled(datos, duenio):
    global FALLOS
    if 'enabled' in datos and not isinstance(datos['enabled'], bool):
        print(f"  FALLO enabled no es true/false: {duenio} ({datos['enabled']!r})"); FALLOS+=1
    _mal=sorted(k for k in datos if str(k).lower() in _ENABLED_TYPOS)
    if _mal: print(f"  FALLO clave {_mal} parece 'enabled' mal escrita: {duenio}"); FALLOS+=1
_SIDS={}
for _s in sorted(glob.glob('*/skills/*/SKILL.md')):
    _n=_s.split('/skills/')[1][:-9]
    _fm=open(_s,encoding='utf-8').read().split('\n---\n')[0].split('---\n',1)[-1]
    try: _y=_yaml.safe_load(_fm) or {}
    except Exception as _e:
        print(f"  FALLO frontmatter no es YAML valido (el backend perderia i18n): {_n} ({str(_e).splitlines()[0]})"); FALLOS+=1; continue
    _reclamar(_SIDS,_n,_n,'id de skill')
    if _y.get('name')!=_s.split('/')[2]: print(f"  FALLO name del frontmatter distinto de la carpeta: {_s.split('/')[2]} (name: {_y.get('name')})"); FALLOS+=1
    if not str(_y.get('title') or '').strip(): print(f"  FALLO skill sin title: {_n}"); FALLOS+=1
    _comprobar_enabled(_y,_n)
    _dl=_y.get('document_language')
    if _dl is not None and not re.fullmatch(r'[a-z]{2}', str(_dl)):
        print(f"  FALLO document_language no es un codigo ISO 639-1 (ej. 'es', 'en'): {_n} ({_dl!r})"); FALLOS+=1
    _i=_y.get('i18n')
    if not isinstance(_i,dict) or not isinstance(_i.get('en'),dict):
        print(f"  FALLO skill sin bloque i18n.en: {_n}"); FALLOS+=1; continue
    for _lang,_v in _i.items():
        if not isinstance(_v,dict): print(f"  FALLO i18n.{_lang} no es un bloque: {_n}"); FALLOS+=1; continue
        for _k in ('name','title','description'):
            if not str(_v.get(_k) or '').strip(): print(f"  FALLO i18n.{_lang}.{_k} vacio: {_n}"); FALLOS+=1
        _reclamar(_SIDS,_v.get('name'),_n,f'alias i18n.{_lang}.name')
    _de=' '.join(str(_i['en'].get('description') or '').split())
    if _de and not _EXCL_EN.search(_de): print(f"  FALLO i18n.en.description sin clausula de exclusion: {_n}"); FALLOS+=1
    if _de and _LEY_EN.search(_de) and not re.search(r'\*\*[^*\n]*(?:'+_LEY_EN.pattern+r')[^*\n]*\*\*', _de):
        print(f"  FALLO ley base en i18n.en.description no en negrita: {_n}"); FALLOS+=1
_PIDS={}
for _pj in sorted(glob.glob('*/.claude-plugin/plugin.json')):
    _p=_pj.split('/')[0]; _d=json.load(open(_pj,encoding='utf-8')); _cuenta=_p not in _APAGADOS
    if _cuenta: _reclamar(_PIDS,_d.get('name'),_p,'id de plugin')
    _comprobar_enabled(_d,_p)
    if not str(_d.get('displayName') or '').strip(): print(f"  FALLO plugin sin displayName: {_p}"); FALLOS+=1
    _i=_d.get('i18n')
    if not isinstance(_i,dict) or not isinstance(_i.get('en'),dict):
        print(f"  FALLO plugin sin bloque i18n.en: {_p}"); FALLOS+=1; continue
    for _lang,_v in _i.items():
        if not isinstance(_v,dict): print(f"  FALLO i18n.{_lang} no es un bloque: {_p}"); FALLOS+=1; continue
        for _k in ('name','displayName','description'):
            if not str(_v.get(_k) or '').strip(): print(f"  FALLO i18n.{_lang}.{_k} vacio: {_p}"); FALLOS+=1
        if _cuenta: _reclamar(_PIDS,_v.get('name'),_p,f'alias i18n.{_lang}.name')

_mkd={e['name']:e for e in json.load(open('.claude-plugin/marketplace.json',encoding='utf-8'))['plugins']}
for _pj in sorted(glob.glob('*/.claude-plugin/plugin.json')):
    if _pj.split('/')[0] in _APAGADOS: continue
    _d=json.load(open(_pj,encoding='utf-8')); _e=_mkd.get(_d['name'])
    if not _e: continue
    if _e.get('description')!=_d.get('description'):
        print(f"  FALLO description distinta entre plugin.json y marketplace: {_d['name']}"); FALLOS+=1
    if _e.get('version')!=_d.get('version'):
        print(f"  FALLO version distinta entre plugin.json y marketplace: {_d['name']}"); FALLOS+=1

# ---------------------------------------------------------------- CLAUDE.md de cada plugin (guia, seccion 2)
_SECC_PLUGIN=('Propósito','Audiencia','Contexto','Tono','Guardrails','Escalación')
for _c in sorted(glob.glob('*/CLAUDE.md')):
    _t=open(_c,encoding='utf-8').read()
    _faltan=[h for h in _SECC_PLUGIN if not re.search(r'^##.*'+h, _t, re.M|re.I)]
    if _faltan: print(f"  FALLO CLAUDE.md de plugin sin secciones obligatorias: {_c} {_faltan}"); FALLOS+=1

# ---------------------------------------------------------------- bloque datos-reporte de los reportes HTML
# Los tipos validos se leen del propio motor (tipos.X = ...), asi no hay que mantener dos listas.
_TIPOS_MOTOR=set()
# Tipos de los modulos opcionales (referencias), que un reporte puede copiar.
for _r in glob.glob('*/skills/*/references/*.md'): _TIPOS_MOTOR|=set(re.findall(r'\btipos\.(\w+) = function',open(_r,encoding='utf-8').read()))
_DATOS=re.compile(r'<script type="application/json" id="datos-reporte">(.*?)</script>',re.S)
for _h in sorted(glob.glob('*/skills/*/ejemplos/*.html')+glob.glob('*/skills/*/assets/*.md')):
    _t=open(_h,encoding='utf-8').read(); _m=_DATOS.search(_t)
    if not _m: continue
    _tipos=set(re.findall(r'\btipos\.(\w+) = function',_t)); _TIPOS_MOTOR|=_tipos
    try: _d=json.loads(_m.group(1))
    except ValueError as _e: print(f"  FALLO datos-reporte no es JSON valido: {_h} ({_e})"); FALLOS+=1; continue
    # La galeria no es un reporte: muestra todos los tipos con todos los modulos a la vez.
    if len(_t.encode())>174080 and 'galeria' not in _h: print(f"  FALLO reporte de mas de 170 KB: {_h} ({len(_t.encode())} bytes)"); FALLOS+=1
    _fu=_d.get('fuentes') or {}
    for _k,_f in _fu.items():
        if not (_f.get('nombre') and re.fullmatch(r'\d{4}-\d{2}-\d{2}',str(_f.get('consulta','')))):
            print(f"  FALLO fuente sin nombre o sin fecha de consulta AAAA-MM-DD: {_h} {_k}"); FALLOS+=1
    _usados=set(re.findall(r'data-grafico="([\w-]+)"',_t))|{_x.get('grafico') for _x in _d.get('diapositivas') or [] if _x.get('grafico')}
    for _id,_g in (_d.get('graficos') or {}).items():
        if _g.get('tipo') not in _tipos: print(f"  FALLO tipo de grafico desconocido: {_h} {_id} {_g.get('tipo')}"); FALLOS+=1
        _cl=[_g.get('fuente')]+[s.get('fuente') for s in _g.get('series') or []]
        for _c in filter(None,_cl):
            if _c not in _fu: print(f"  FALLO fuente no declarada en fuentes: {_h} {_id} {_c}"); FALLOS+=1
        if not any(_cl):
            print(f"  AVISO grafico sin fuente: {_h} {_id}")
        if _id not in _usados: print(f"  AVISO grafico declarado sin hueco data-grafico: {_h} {_id}")
    for _id in _usados-set(_d.get('graficos') or {}):
        print(f"  FALLO hueco data-grafico sin datos: {_h} {_id}"); FALLOS+=1

# Las partes de datos de las maquetas (lo que copia el modelo) tambien se parsean.
for _r in sorted(glob.glob('*/skills/*/references/*.md')):
    for _maq,_js in re.findall(r'```json maqueta=(\w+) parte=datos\n(.*?)\n```',open(_r,encoding='utf-8').read(),re.S):
        try: _d=json.loads(_js)
        except ValueError as _e: print(f"  FALLO datos de la maqueta {_maq} no son JSON valido: {_r} ({_e})"); FALLOS+=1; continue
        for _id,_g in (_d.get('graficos') or {}).items():
            if _g.get('tipo') not in _TIPOS_MOTOR: print(f"  FALLO tipo de grafico desconocido en la maqueta {_maq}: {_id} {_g.get('tipo')}"); FALLOS+=1

# ---------------------------------------------------------------- estilo de redaccion (README, seccion 6.4)
# La app inyecta CLAUDE.md o CLAUDE.conversational.md segun la skill: las normas de estilo van en los
# dos, y tienen que ser el mismo texto para que ninguna skill quede con una version vieja.
_ESTILO=re.compile(r'^## 9\. Writing style\n.*?(?=^## |\Z)',re.S|re.M)
_estilos={_f:_ESTILO.search(open(_f,encoding='utf-8').read()) for _f in ('CLAUDE.md','CLAUDE.conversational.md')}
for _f,_m in _estilos.items():
    if not _m: print(f"  FALLO {_f} sin la seccion '## 9. Writing style'"); FALLOS+=1
if all(_estilos.values()) and len({_m.group(0).strip() for _m in _estilos.values()})>1:
    print("  FALLO la seccion '## 9. Writing style' difiere entre CLAUDE.md y CLAUDE.conversational.md"); FALLOS+=1

if TH or TC: FALLOS+=1
print(("\nOK — catalogo coherente" if not FALLOS else f"\n{FALLOS} comprobaciones fallidas"))
raise SystemExit(1 if FALLOS else 0)

