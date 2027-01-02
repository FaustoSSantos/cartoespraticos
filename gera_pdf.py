"""Gera os PDFs dos resumos na pasta pdf: python3 gera_pdf.py (--tudo refaz todos)
Usa a própria tela do aplicativo (index.html?pdf=ID), no Chrome, pelo Playwright. Refaz só o que mudou."""
import hashlib, http.server, json, pathlib, re, sys, threading, functools
VERSAO='4'  # aumentar quando mudar o desenho do PDF no index.html
RAIZ=pathlib.Path(__file__).resolve().parent; PASTA=RAIZ/'pdf'
def marcas():
    c=json.loads((RAIZ/'cartoes.json').read_text('utf-8'))['cartoes']; r=json.loads((RAIZ/'resumos.json').read_text('utf-8'))
    c={x['id']:x for x in c}; h=lambda o:hashlib.sha256((VERSAO+json.dumps(o,ensure_ascii=False,sort_keys=True)).encode()).hexdigest()[:16]
    m={}; grupo={}
    for x in r['resumos']:
        figs=x['figuras']+re.findall(r'\["fig", "(\w+)"\]',json.dumps([x['entenda'],x['aprofunde']]))
        k=c[x['id']]; m[x['id']]=h([x,k['pergunta'],k.get('termos'),k['materia'],[r['figuras'][f] for f in figs],[r['questoes'][q] for q in x.get('questoes',[])]]+([[r['casos'][q[0]] for q in x['casos']]] if x.get('casos') else []))
        for g in (k['materia'],'todos'): grupo.setdefault(g,[]).append(x['id'])
    for g,l in grupo.items(): m[g]=h([m[i] for i in l])
    return m
def main():
    PASTA.mkdir(exist_ok=True); lista=PASTA/'lista.json'; m=marcas()
    velho=json.loads(lista.read_text()) if lista.exists() and '--tudo' not in sys.argv else {}
    fazer=[k for k in m if velho.get(k)!=m[k] or not (PASTA/f'{k}.pdf').exists()]
    for f in PASTA.glob('*.pdf'):
        if f.stem not in m: f.unlink()
    if fazer:
        class S(http.server.SimpleHTTPRequestHandler):
            def log_message(self,*a): pass
        s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(S,directory=str(RAIZ))); threading.Thread(target=s.serve_forever,daemon=True).start()
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            try: b=p.chromium.launch(channel='chrome')
            except Exception: b=p.chromium.launch()
            pg=b.new_context(service_workers='block',color_scheme='light').new_page()
            for k in fazer:
                pg.goto(f'http://127.0.0.1:{s.server_port}/index.html?pdf={k}'); pg.wait_for_selector('body[data-pronto]',state='attached',timeout=60000); pg.evaluate('document.fonts.ready')
                pg.pdf(path=str(PASTA/f'{k}.pdf'),format='A4',print_background=True,display_header_footer=True,header_template='<span></span>',
                    footer_template='<div style="font:8px Arial;color:#555;width:100%;padding:0 16mm;display:flex;justify-content:space-between"><span>Resumos do concurso de prático</span><span><span class="pageNumber"></span> de <span class="totalPages"></span></span></div>',
                    margin=dict(top='14mm',bottom='16mm',left='16mm',right='16mm'))
            b.close()
        s.shutdown()
    lista.write_text(json.dumps(m,indent=0)+'\n'); print(f'{len(fazer)} PDFs refeitos, {len(m)} no total.')
if __name__=='__main__': main()
