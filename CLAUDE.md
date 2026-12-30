# Como atualizar os cartões

O aplicativo é servido pelo GitHub Pages a partir da branch `main`. Para acrescentar cartões, edite só `cartoes.json`, rode `python3 verifica.py`, faça commit e push na `main`. O celular baixa a novidade ao abrir o aplicativo com internet.

## Regras do bate-bola
- Uma pergunta de cada vez, sem dica, no estilo da prova. Uma em cada cinco em inglês.
- Só entra cartão de pergunta que foi feita na conversa e cuja explicação foi entendida. O que foi errado vira cartão; resposta imprecisa conta como erro.
- Não acrescentar perguntas por conta própria.
- Pergunta em inglês tem resposta em inglês, com os termos traduzidos.
- Todo cartão tem os termos em inglês, sempre, sem o usuário precisar pedir, e os termos novos vão para o glossário.
- Cartão de manobra leva figura.
- Todo cartão de RIPEAM leva figura, sempre, sem o usuário precisar pedir (luzes, marcas, sinais sonoros ou situação de manobra). O `verifica.py` acusa se faltar.
- Todo cartão que envolve sinais náuticos leva a ilustração desses sinais, sempre: boias e balizas (cores, forma, marca de tope), ritmo e cor das luzes, marcas de dia e bandeiras. Se o texto cita mais de um sinal, ilustrar todos os que o cartão ensina, com `[[chave]]` junto do trecho. O `verifica.py` acusa se o cartão não tiver nenhuma figura.
- Conferir legislação no texto oficial.
- A referência principal é a NORMAM-311/DPC em vigor (repositório privado `materialdeestudo`: `textos/normam-311.txt` e `editais/bibliografia-normam-311.md`). Toda pergunta sai do programa (Anexo 2-A) e da bibliografia (Anexo 2-B) dela. O edital de 2012 serve só como histórico.
- Antes de montar a resposta, ver nessa bibliografia qual livro ou norma trata do assunto. Usar os termos dessa fonte e citá-la no cartão, em `<b>Fonte:</b>`.
- Em cartão novo, procurar o assunto nas provas de 2006, 2008, 2011 e 2012 (`materialdeestudo`, `textos/prova-ANO.txt` e `provas/indice-por-tema.md`). Se caiu, pôr `<b>Já caiu:</b>` com ano, número da questão e o que a banca cobrou, em resumo, sem copiar o enunciado. Se não caiu, não pôr nada.
- Gabarito antigo não é prova de que a resposta vale hoje. Se a questão depende de norma, conferir na norma em vigor e, se mudou o número ou o conteúdo, pôr `<b>Atenção, a norma mudou:</b>`.

## Formato
- Cartão: `id` fixo (não mudar, guarda a marcação de "rever"), `materia`, `pergunta`, `resposta`, `rever`, `figura` opcional.
- Matérias: `manobra`, `navegacao`, `legislacao`, `arte`, `meteo`, `comunicacoes`, `gerais`.
- Na resposta: `<b>` para negrito, `|` para quebrar a linha, `[[chave]]` para pôr uma figura no meio.
- Ordem: nome certo e enunciado, por quê, pegadinha, inglês, macete. Todo cartão tem macete.
- Figuras: SVG com `viewBox` de 460 por 290, `currentColor` nos traços e nos textos neutros, `aria-label` descrevendo. Toda letra ou sigla que aparece na figura é explicada no texto do cartão ou na legenda.
- Todo termo novo em inglês entra também em `glossario`.
