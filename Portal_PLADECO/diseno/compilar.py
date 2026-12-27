#!/usr/bin/env python3
"""Une diseno/fuente/*.css en diseno/sistema.css.
   Cada declaración queda con !important dentro de una capa (@layer): así gana a los estilos antiguos del portal
   sin tener que repetir selectores, y el alto contraste (capa ds-modos, en index.html) le gana a esta.
   Uso: python3 diseno/compilar.py"""
import re,os,glob
D=os.path.dirname(os.path.abspath(__file__))
L=dict(
 TARJETAS='.stat-chip,.arg-card,.testimonio-card,.sna-m-stat,.diag-card,.meta-card,.anest-block,.cp-repo-item,.censo-mini,.erd-deliberacion,.censo-kpi,.gr-block,.mbf-dato,.tc-seg,.me-sna-metric,.fin-recom,.sg-breve-cifras,.erd-cascada,.gob-metric,.hz-num,.hz-codename,.rd-panel,.anest-recom,.tc-fig,.ict-var-card,.foda-stat,.cgr-kpi,.gr-instr-desc,.me-chip,.team-card,.trust-badge,.contexto-metodo-item,.fuente-info-card,.contexto-pilar,.contexto-section,.hist-stat,.ict-cc,.erd-agenda,.anest-perfil,.ci-sintesis-item,.fin-cx-card,.fin-traj-card,.censo-svc,.cmp-stat,.mvv-card,.mvv-objetivo,.ficha-puente,.idx-metodo,.ini-d,.ficha-card,.rsa-box,.rsa-tray,.hz-card,.graf-int-card,.mbht-chart-card,.cmp-summary-card,.comparador-col,.ded-bloque,.legal-doc,.visit-chart-card,.hist-marco,.hist-biblio,.ict-scard,.ict-insight,.ict-agrup-card,.foda-card,.foda-q-card,.gr-author,.gr-authors,.gr-territory-card,.gr-source,.report-form,.tr-card,.mbht-rank-card,.tc-doc,.tc-cita,.ci-duel-card,.ini-wrap,.is-wrap,.cg-wrap,.com-timeline,.ce-panel,.tp-map-card,.prosp-ficha,.quiz-box,.visit-setup-box,.finding-card,.sr-card,.fin-hall-card,.ds-cite,.ficha-puente-card,.sv-acard,.mtr-card,.erd-eje,.cp-tl-item,.nna-card,.apm-card,.cg-list-card,.ict-method-block,.ict-hall-card,.anest-index-focos,.mbht-rec-card,.mbht-rec-marco,.mbht-rec-evidencia,.me-ec,.mv-tl-item,.gf-ficha,.mv-desafio,.tz-node,.hist-card,.hist-marco-card,.gr-biblio-card,.cp-lazo-card,.strat-card,.hist-biblio-block,.gk-card,.cg-note-card,.gr-exp-card,.mbht-dim-card,.comp-card,.dataset-card,.ict-glos-card,.anest-index-card,.mbht-intro,.edu-card,.is-datecard,.dcd-linea,.sg-ficha,.sv-corridor,.fp-panel,.ods-detail,.mcual,.dsq-bloque,.dag-pila>div,.testi-card',
 INDICADORES='.kpi,.sv-kpi,.fin-kpi,.cg-kpi,.cp-kpi,.visit-kpi,.mbht-kpi,.anest-stat,.sem-stat',
 NOTAS='.nota-blk,.callout,.fx-nota,.is-linea,.map-meta,.quote-block,.foda-quote,.arg-quote,.me-note-box,.fin-cx-nota,.fin-note,.sna-m-note,.rsa-gov,.rsa-q,.gr-exp-quote,.gr-block-quote,.gr-legal-cite,.hz-note,.dsq-lect,.contexto-legal,.hist-lead-quote,.hist-closing,.comp-insight,.ict-doc-cta,.sg-hallazgos,.mcual-lim,.erd-io,.ods-note,.tr-note,.da-license-banner,.ci-sintesis,.me-sankey-intro,.mtr-prov-banner,.fin-thesis,.cp-legal,.cp-prov,.is-lectura,.is-analisis,.cg-estado-nota,.terr-escala,.ce-agua,.visit-chart-desc,.me-d3-aviso,.segd-nudo,.anest-table-wrap+p.nota',
 OSCUROS='.contexto-header,.hist-hero,.ficha-hero,.ficha-inv-hero,.erd-hero,.gr-result,.newsletter-box,.anest-hero,.mbht-hero,.ict-hero,.resumen-hero,.gr-smart-card,.portal-cta,.ict-sp-hero',
)
L['CLARAS']=','.join(c for c in L['TARJETAS'].split(',') if not re.match(r'\.(ict-scard|ict-glos|foda-)',c))
def imp(css):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S);out=[];i=0
    def bloque(t):
        # t: texto entre llaves sin anidar
        ds=[];n=0;b=''
        for ch in t:
            if ch=='(':n+=1
            if ch==')':n-=1
            if ch==';' and n==0:ds.append(b);b=''
            else:b+=ch
        ds.append(b)
        return ';'.join(d.strip()+('' if '!important' in d else '!important') for d in ds if d.strip())
    def rec(t):
        r='';i=0
        while i<len(t):
            j=t.find('{',i)
            if j<0:break
            sel=' '.join(t[i:j].split());n=1;k=j+1
            while n:
                n+=(t[k]=='{')-(t[k]=='}');k+=1
            cu=t[j+1:k-1]
            if sel.startswith('@keyframes'):r+=sel+'{'+' '.join(cu.split())+'}\n'
            elif sel.startswith('@'):r+=sel+'{\n'+rec(cu)+'}\n'
            else:r+=sel+'{'+bloque(' '.join(cu.split()))+'}\n'
            i=k
        return r
    return rec(css)
def lee(f):
    s=open(f,encoding='utf-8').read()
    for k,v in L.items():s=s.replace(':is(%s)'%k,':is(%s)'%v)
    return s
if __name__=='__main__':
    F=sorted(glob.glob(D+'/fuente/*.css'));o='/* GENERADO por diseno/compilar.py desde diseno/fuente/ · no editar aquí. Documentación: diseno/SISTEMA.md */\n@layer ds-modos,ds-tema,ds;\n@layer ds-modos{.pv-hidden,.al-oculto,#miga[hidden],.fx-tabs[hidden],.fx-panel[hidden],.pt-lista[hidden],.pt-tab[hidden],.kpi[hidden],.us[hidden],.vg-fila[hidden],.hero-estado[hidden],section[hidden]{display:none!important}}\n@media screen{\n'
    # el tema oscuro va en una capa que gana a la general
    for f in F:o+='@layer %s{\n%s}\n'%('ds-tema' if 'oscuro' in f else 'ds',imp(lee(f)))
    o+='}\n';assert o.count('{')==o.count('}')
    open(D+'/sistema.css','w',encoding='utf-8').write(o);print('sistema.css',len(o),'bytes')
