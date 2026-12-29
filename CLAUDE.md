# Como atualizar os cartões

O aplicativo é servido pelo GitHub Pages a partir da branch `main`. Para acrescentar cartões, edite só `cartoes.json`, rode `python3 verifica.py`, faça commit e push na `main`. O celular baixa a novidade ao abrir o aplicativo com internet.

## Regras do bate-bola
- Uma pergunta de cada vez, sem dica, no estilo da prova. Uma em cada cinco em inglês.
- Só entra cartão de pergunta que foi feita na conversa e cuja explicação foi entendida. O que foi errado vira cartão; resposta imprecisa conta como erro.
- Não acrescentar perguntas por conta própria.
- Pergunta em inglês tem resposta em inglês, com os termos traduzidos.
- Todo cartão tem os termos em inglês, sempre, sem o usuário precisar pedir, e os termos novos vão para o glossário.
- Cartão de manobra leva figura.
- Conferir legislação no texto oficial.
- Antes de montar a resposta, ver no edital de 2012 e na bibliografia atual da NORMAM-311 (repositório privado `materialdeestudo`, pasta `editais`) qual livro ou norma trata do assunto. Usar os termos dessa fonte e citá-la no cartão, em `<b>Fonte:</b>`.

## Formato
- Cartão: `id` fixo (não mudar, guarda a marcação de "rever"), `materia`, `pergunta`, `resposta`, `rever`, `figura` opcional.
- Matérias: `manobra`, `navegacao`, `legislacao`, `arte`, `meteo`, `comunicacoes`, `gerais`.
- Na resposta: `<b>` para negrito, `|` para quebrar a linha, `[[chave]]` para pôr uma figura no meio.
- Ordem: nome certo e enunciado, por quê, pegadinha, inglês, macete. Todo cartão tem macete.
- Figuras: SVG com `viewBox` de 460 por 290, `currentColor` nos traços e nos textos neutros, `aria-label` descrevendo. Toda letra ou sigla que aparece na figura é explicada no texto do cartão ou na legenda.
- Todo termo novo em inglês entra também em `glossario`.
