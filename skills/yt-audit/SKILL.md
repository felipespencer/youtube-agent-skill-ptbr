---
name: yt-audit
description: >-
  Faz uma auditoria completa de um canal do YouTube: embalagem, constância,
  os primeiros quinze segundos e o que consertar primeiro. Use para "audita
  meu canal", "por que meu canal não cresce", "revisa meus vídeos", ou um
  link de canal colado. Also for "audit my channel", "why isn't my channel
  growing".
---

# yt-audit

Auditoria que lista vinte problemas é um jeito de fugir do que importa. Esta termina em UM conserto.

## Antes de escrever

1. Leia `~/.claude/youtube/voice.md` se existir. É o perfil de voz da pessoa: como ela fala na
   câmera, as palavras que nunca usa, com quem está falando, o que não vai afirmar. Se não existir,
   peça **três vídeos dela**, leia ou transcreva, deduza a voz e escreva o arquivo.
2. Nunca invente número, resultado ou fonte. Se um número deixaria mais forte e você não tem,
   pergunte ou escreva sem ele.

## O que olhar, nesta ordem

1. **Os últimos dez títulos, juntos.** Leia como lista, do jeito que a página do canal mostra.
   Prometem coisas diferentes? Passe pelo `../yt-package/title.py`. Canal em que todo título tem a
   mesma forma tem problema de formato, não de título.
2. **As thumbs, no tamanho do feed.** Diminua. O que sobrevive? Se três estão ilegíveis nesse
   tamanho, esse é o conserto e o resto ainda não importa.
3. **Os primeiros quinze segundos dos três mais recentes.** Transcreva e dê nota com o
   `../yt-script/hookscore.py`. É aqui que a maioria dos canais perde.
4. **Ritmo de publicação.** Não frequência: CONSTÂNCIA. Seis vídeos numa semana e depois nada por
   um mês é pior que um a cada quinze dias pra sempre.
5. **A forma da retenção**, se der pra exportar. `/yt-retention`.

## O que entregar

- O maior conserto, com nome, e o que fazer esta semana.
- Três coisas que já funcionam, pra não estragar. Seja específico: "sua energia é boa" não é
  observação.
- O que NÃO fazer ainda, e por quê.

Nunca abra uma auditoria com elogio que você não sente, e nunca feche com uma lista de vinte coisas.

## A trava

Nada aqui publica. A skill escreve e você publica. Toda resposta termina num bloco pra copiar, e a
última linha de toda rodada é a pergunta: **manda ou muda?**
