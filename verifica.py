"""Confere cartoes.json, resumos.json e os PDFs antes de subir: python3 verifica.py"""
import json, re, sys
from gera_pdf import marcas, PASTA
M={'manobra','navegacao','legislacao','arte','meteo','comunicacoes','gerais'}
d=json.load(open('cartoes.json',encoding='utf-8')); s=json.load(open('resumos.json',encoding='utf-8')); e=[]
ids=[c['id'] for c in d['cartoes']]; R={r['id']:r for r in s['resumos']}
e+=[f'id repetido: {i}' for i in set(ids) if ids.count(i)>1]
if len(R)!=len(s['resumos']): e.append('resumo repetido')
e+=[f'{i}: resumo sem cartão' for i in R if i not in ids]
for c in d['cartoes']:
    i=c['id']
    if c['materia'] not in M: e.append(f"{i}: matéria desconhecida")
    if not c['pergunta'] or not c['resposta']: e.append(f"{i}: vazio")
    if c.get('figura') or '[[' in c['resposta']: e.append(f"{i}: figura no cartão; ela vai no resumo")
    if 'Macete:' in c['resposta']: e.append(f"{i}: macete no cartão; ele vai no resumo")
    if len(c['resposta'])>1000: e.append(f"{i}: resposta longa demais; o detalhe vai no resumo")
    if not c.get('termos'): e.append(f"{i}: sem termos em inglês")
    r=R.get(i)
    if not r: e.append(f"{i}: sem resumo"); continue
    for k in ('titulo','essencia','aprofunde','macete','ingles','fonte','ligue'):
        if not r.get(k): e.append(f"{i}: resumo sem {k}")
    if len(r['teste'])<2: e.append(f"{i}: resumo com menos de 2 perguntas no teste")
    if len(r.get('pegadinhas') or [])<3: e.append(f"{i}: resumo com menos de 3 pegadinhas")
    S=r.get('situacoes') or []
    if not S: e.append(f"{i}: resumo sem situação prática")
    e+=[f"{i}: situação incompleta" for x in S if not x.get('texto') or not x.get('pergunta') or len(x.get('solucao') or [])<2]
    for q in r.get('questoes',[]):
        z=s['questoes'].get(q)
        if not z: e.append(f"{i}: questão {q} não está no banco")
    e+=[f"{i}: caso {q[0]} incompleto ou fora do banco" for q in r.get('casos',[]) if q[0] not in s['casos'] or not q[1]]
    B=r['entenda']+[b for _,l in r['aprofunde'] for b in l]
    figs=r['figuras']+[b[1] for b in B if b[0]=='fig']
    e+=[f"{i}: falta a figura {f}" for f in figs if f not in s['figuras']]
    e+=[f"{i}: bloco desconhecido {b[0]}" for b in B if b[0] not in ('p','ul','ol','tab','fig')]
    e+=[f"{i}: tabela com linhas de tamanhos diferentes" for b in B if b[0]=='tab' and len({len(l) for l in b[1]})>1]
    e+=[f"{i}: ligação para resumo que não existe: {l}" for l in r['ligue'] if l not in R]
    t=c['pergunta']+c['resposta']
    if 'RIPEAM' in t and not figs: e.append(f"{i}: resumo de RIPEAM sem figura")
    if re.search(r'marca de tope|perigo isolado|sina(l|is) (cardina|latera|especia)|balizamento|águas seguras|lampejo|\bbandeira|boia (de emergência|lateral|cardinal|encarnada|verde)|topmark|marking buoy',t,re.I) and not figs: e.append(f"{i}: resumo de sinal náutico sem figura")
for k,z in s['casos'].items():
    if not all(z.get(x) for x in ('nome','onde','fatos','causa','fonte')) or not z.get('url','').startswith('https://'): e.append(f'caso {k}: incompleto')
for k,z in s['questoes'].items():
    if len(z['opcoes'])!=5 or not z['texto'] or not z['comentario'] or (z['gabarito'] not in list('abcde') and not z.get('anulada')): e.append(f'questão {k}: incompleta')
t=[g['ingles'].lower() for g in d['glossario']]
e+=[f'termo repetido: {i}' for i in set(t) if t.count(i)>1]
e+=[f"{g['ingles']}: matéria desconhecida" for g in d['glossario'] if g['materia'] not in M]
try: L=json.load(open(PASTA/'lista.json'))
except FileNotFoundError: L={}
velhos=[k for k,v in marcas().items() if L.get(k)!=v or not (PASTA/f'{k}.pdf').exists()]
if velhos: e.append(f"PDF desatualizado ({len(velhos)}): rode python3 gera_pdf.py")
print('\n'.join(e) or f"Tudo certo: {len(ids)} cartões, {len(R)} resumos, {len(t)} termos, {len(s['figuras'])} figuras."); sys.exit(bool(e))
