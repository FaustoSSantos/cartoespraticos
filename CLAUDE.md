# Como atualizar os cartões

O aplicativo é servido pelo GitHub Pages a partir da branch `main`. Para acrescentar cartões, edite `cartoes.json` (o cartão) e `resumos.json` (o resumo dele, obrigatório), rode `python3 gera_pdf.py` e depois `python3 verifica.py`, faça commit e push na `main`. O celular baixa a novidade ao abrir o aplicativo com internet.

## Regras do bate-bola
- Uma pergunta de cada vez, sem dica, no estilo da prova. Uma em cada cinco em inglês.
- Só entra cartão de pergunta que foi feita na conversa e cuja explicação foi entendida. O que foi errado vira cartão; resposta imprecisa conta como erro.
- Não acrescentar perguntas por conta própria.
- Pergunta em inglês tem resposta em inglês, com os termos traduzidos.
- Todo cartão tem os termos em inglês, sempre, sem o usuário precisar pedir, e os termos novos vão para o glossário.
- As figuras ficam só no resumo. A resposta do cartão é só texto.
- Resumo de manobra leva figura.
- Todo resumo de RIPEAM leva figura, sempre, sem o usuário precisar pedir (luzes, marcas, sinais sonoros ou situação de manobra). O `verifica.py` acusa se faltar.
- Todo resumo que envolve sinais náuticos leva a ilustração desses sinais, sempre: boias e balizas (cores, forma, marca de tope), ritmo e cor das luzes, marcas de dia e bandeiras. Se o texto cita mais de um sinal, ilustrar todos os que o resumo ensina, com `["fig","chave"]` junto do trecho. O `verifica.py` acusa se o resumo não tiver nenhuma figura.
- Conferir legislação no texto oficial.
- A referência principal é a NORMAM-311/DPC em vigor (repositório privado `materialdeestudo`: `textos/normam-311.txt` e `editais/bibliografia-normam-311.md`). Toda pergunta sai do programa (Anexo 2-A) e da bibliografia (Anexo 2-B) dela. O edital de 2012 serve só como histórico.
- Antes de montar a resposta, ver nessa bibliografia qual livro ou norma trata do assunto. Usar os termos dessa fonte e citá-la no resumo, em `fonte`. Não citar como consultada uma obra que não está no repositório: dizer que falta conferir.
- Em cartão novo, procurar o assunto nas provas de 2006, 2008, 2011 e 2012 (`materialdeestudo`, `textos/prova-ANO.txt` e `provas/indice-por-tema.md`). Se caiu, pôr a questão na íntegra no banco `questoes` do `resumos.json` (copiar do texto por programa, sem redigitar, e conferir no PDF), citar a chave `ANO-NÚMERO` em `questoes` do resumo e preencher `jacaiu` com o que a banca cobrou, em resumo. O gabarito fica sempre escondido até o usuário tocar. Se não caiu, não pôr nada.
- **Regra geral: tudo que já caiu em prova entra no resumo do tema**, na íntegra e com gabarito escondido, inclusive em cartão antigo. Vale também para questão vizinha, que cobre o mesmo assunto por outro ângulo. O que a questão ensina e o resumo ainda não explica entra no comentário ou no próprio resumo.
- Gabarito antigo não é prova de que a resposta vale hoje. Se a questão depende de norma, conferir na norma em vigor e, se mudou o número ou o conteúdo, preencher `norma` no resumo.

## Regras confirmadas pelo Fausto em 01/01/2027
Ele reviu todas as regras e manteve todas. Estas ainda não estavam escritas aqui:
- Não repetir no bate-bola tema que já virou cartão ou já foi perguntado. Perguntar também o que nunca caiu.
- Corrigir o inglês dele quando soar como tradução literal, e corrigir todo termo que não seja o técnico.
- Edição antiga de livro é só apoio. Material de cursinho é só guia: tudo se confere na norma e na bibliografia.
- Se a norma mudou algo que está num cartão, corrigir o cartão.
- Questões de cálculo ficam para depois, em sessão própria com papel e caneta, passo a passo e com muitos exercícios.
- Por voz, explicar devagar, em partes pequenas, e perguntar só depois de terminar o resumo.

## Cartão e resumo
- **Resposta do cartão:** só o que a banca espera que o candidato escreva numa prova dissertativa. Texto corrido, linguagem técnica, em geral de 60 a 130 palavras, sem figura, macete, pegadinha nem histórico. Pergunta em inglês, resposta em inglês.
- **Resumo:** o material denso, com as figuras. Mais informação que a resposta, sempre fiel à bibliografia da NORMAM-311.
- **Técnicas usadas no resumo, manter todas:** pergunta antes de ler (pré-teste), ideia central em destaque, o porquê de cada coisa, tabela de comparação, conta resolvida, situação prática, figura junto do texto, números para gravar, macete, teste com resposta escondida, explicar com as próprias palavras, ligação com outros resumos e revisão espaçada (1, 3, 7, 16, 35 e 90 dias).

- **Pegadinhas (obrigatórias, regra permanente do Fausto, 01/01/2027):** todo resumo, novo ou antigo, tem pelo menos 3 pegadinhas: as situações que podem gerar dúvida no candidato. Dizer a ideia errada que engana, o certo e o porquê, em frases curtas. Procurar primeiro no que a banca já usou para enganar (opções erradas das provas), depois nas exceções da norma, nos termos parecidos e nos casos-limite. Exemplos dele: plataforma flutuante é embarcação, então é abalroação, e não colisão; o soldador que morreu a bordo com o navio em dique dá IAFN. Só o que a fonte do resumo sustenta. As pegadinhas não entram na resposta do cartão. O `verifica.py` acusa se faltar.
- **Situações práticas (obrigatórias, seção "Na prática"):** pelo menos uma por resumo, no estilo "você está conduzindo um navio, acontece isto: o que você faz?". Dar navio, vento, corrente, rebocadores ou o que importar; pedir uma decisão, e não uma definição; resolver em passos, com o porquê e a conta conferida. Partir das provas (preencher `prova` com ano e questão, sem copiar o enunciado) ou da bibliografia. Número de porto real, só se estiver em fonte oficial. Situação de cartão em inglês é em inglês. As situações não entram na resposta do cartão.
- **Casos reais (seção "Caso real"):** quando o tema pode causar acidente e houver caso conhecido, no Brasil ou no exterior, com investigação oficial (Tribunal Marítimo, NTSB, MAIB, ATSB e outros), pôr no resumo o que aconteceu, o que a investigação apontou e a lição para o tema. Só com fonte consultada e ligada. Separar o que a investigação concluiu do que é lição nossa, e dizer quando a causa oficial falta conferir. Se não houver caso, não pôr nada. O caso não entra na resposta do cartão.
- As provas de 2006, 2008, 2011 e 2012 são objetivas, de múltipla escolha. A NORMAM-311 não fixa o formato: quem define é o edital.

## Formato
- `cartoes.json`: `cartoes` e `glossario`. Cartão: `id` fixo (não mudar, guarda a marcação de "rever" e a data de revisão), `materia`, `pergunta`, `resposta`, `rever`, `termos` (termos em inglês, separados por ponto e vírgula, mostrados em letra menor abaixo da resposta).
- Matérias: `manobra`, `navegacao`, `legislacao`, `arte`, `meteo`, `comunicacoes`, `gerais`.
- Na resposta: `|` separa parágrafos.
- `resumos.json`: `resumos` e `figuras`. Resumo, com o mesmo `id` do cartão: `titulo`, `essencia`, `figuras` (chaves), `entenda` (blocos), `aprofunde` (lista de `[subtítulo, blocos]`), `numeros` (`[número, significado]`), `pegadinhas` (pelo menos 3), `macete` (obrigatório), `ingles` (textos em inglês), `questoes` (chaves do banco), `jacaiu`, `norma`, `situacoes` (lista de `texto`, `pergunta`, `solucao` em passos e `prova`, que pode ficar vazia), `casos` (lista de `[chave, lição]`, opcional), `teste` (`[pergunta, resposta]`, pelo menos 2), `ligue` (ids), `fonte` (obrigatória).
- `casos` (banco, na raiz do `resumos.json`): `nome`, `onde`, `fatos`, `causa`, `fonte` e `url`.
- `questoes` (banco, na raiz do `resumos.json`): chave `ANO-NÚMERO`; `ano`, `n`, `texto` (blocos `["p",texto]` ou `["pre",tabela]`), `opcoes` (cinco), `gabarito` (letra), `comentario` (por que a certa é a certa) e `anulada`, se for o caso.
- Blocos: `["p",texto]`, `["ul",[itens]]`, `["ol",[itens]]`, `["tab",[linhas]]` (a primeira linha é o cabeçalho), `["fig",chave]`. Negrito com `<b>`.
- Figuras: SVG com `viewBox` de 460 por 290, `currentColor` nos traços e nos textos neutros, `aria-label` descrevendo. Toda letra ou sigla que aparece na figura é explicada no resumo ou na legenda.
- Todo termo novo em inglês entra também em `glossario`.
- `pdf/`: um PDF por resumo, um por matéria e um com todos. Não editar à mão: `python3 gera_pdf.py` refaz só o que mudou (precisa do Playwright com Chrome). Se mudar o desenho do PDF no `index.html`, aumentar `VERSAO` no `gera_pdf.py`.
