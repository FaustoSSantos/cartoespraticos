"""Confere cartoes.json antes de subir: python3 verifica.py"""
import json, re, sys
M={'manobra','navegacao','legislacao','arte','meteo','comunicacoes','gerais'}
d=json.load(open('cartoes.json',encoding='utf-8')); e=[]
ids=[c['id'] for c in d['cartoes']]
e+=[f'id repetido: {i}' for i in set(ids) if ids.count(i)>1]
for c in d['cartoes']:
    if c['materia'] not in M: e.append(f"{c['id']}: matéria desconhecida")
    if not c['pergunta'] or not c['resposta']: e.append(f"{c['id']}: vazio")
    for f in ([c['figura']] if c.get('figura') else [])+re.findall(r'\[\[(\w+)\]\]',c['resposta']):
        if f not in d['figuras']: e.append(f"{c['id']}: falta a figura {f}")
    if 'RIPEAM' in c['pergunta']+c['resposta'] and not c.get('figura') and '[[' not in c['resposta']: e.append(f"{c['id']}: cartão de RIPEAM sem figura")
    if re.search(r'marca de tope|perigo isolado|sina(l|is) (cardina|latera|especia)|balizamento|águas seguras|lampejo|\bbandeira|boia (de emergência|lateral|cardinal|encarnada|verde)|topmark|marking buoy',c['pergunta']+c['resposta'],re.I) and not c.get('figura') and '[[' not in c['resposta']: e.append(f"{c['id']}: cartão de sinal náutico sem figura")
    if 'Macete:' not in c['resposta']: e.append(f"{c['id']}: sem macete")
t=[g['ingles'].lower() for g in d['glossario']]
e+=[f'termo repetido: {i}' for i in set(t) if t.count(i)>1]
e+=[f"{g['ingles']}: matéria desconhecida" for g in d['glossario'] if g['materia'] not in M]
print('\n'.join(e) or f"Tudo certo: {len(ids)} cartões, {len(t)} termos, {len(d['figuras'])} figuras."); sys.exit(bool(e))
