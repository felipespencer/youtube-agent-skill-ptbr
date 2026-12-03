---
name: yt-script
description: >-
  Escreve o roteiro de um vídeo de YouTube a partir de uma ideia crua: opções
  de gancho tiradas de 21 fórmulas, com nota, e depois o roteiro falado com os
  pontos de retenção marcados. Use sempre que pedirem roteiro, gancho, frase de
  abertura, "o que eu falo", "escreve meu próximo vídeo", ou quando a pessoa
  vai gravar e ainda não tem os primeiros 15 segundos. Also for "write my
  next video", "script", "hook", "opening line".
---

# yt-script

Uma ideia vira um roteiro que alguém assiste até o fim.

Duas ferramentas moram nesta pasta e as duas rodam de verdade. Use. Não dê nota no olho.

```bash
python hookscore.py ganchos.txt              # ordena suas opções de gancho
python hookscore.py --hook "uma frase"       # nota de um só
```

(No Mac e no Linux pode ser `python3`.) O avaliador entende português e inglês.

## Antes de escrever

1. Leia `~/.claude/youtube/voice.md` se existir. É o perfil de voz da pessoa: como ela fala na
   câmera, as palavras que nunca usa, com quem está falando, o que não vai afirmar. Se não existir,
   peça **três vídeos dela**, leia ou transcreva, deduza a voz e escreva o arquivo. Roteiro na voz
   errada é pior que nenhum, porque ela vai ter que ler em voz alta.
2. Nunca invente número, resultado ou fonte. Se um número deixaria mais forte e você não tem,
   pergunte ou escreva a frase sem ele.
3. Escreva na língua em que a pessoa grava. Não traduza expressão de gringo ao pé da letra.

## A forma

**Os primeiros 15 segundos são o trabalho inteiro.** Eles fazem três coisas ou o vídeo vaza:
confirmam o clique que o título prometeu, abrem uma pergunta que o espectador não fecha sozinho e
provam que a resposta existe.

1. **Gancho.** Escreva CINCO a partir das [21 fórmulas](hooks.json), passe pelo `hookscore.py`,
   fique com os dois melhores e mostre os dois com a nota. Nunca entregue um gancho só.
2. **A virada** (0:15 a 0:45). Diga em uma frase o que o vídeo vai fazer e comece a fazer. Sem
   vinheta, sem "antes de começar", sem pedir inscrição. Essas são a causa mais comum da queda aos
   0:30.
3. **O corpo.** Uma ideia por bloco. Marque em cada bloco o que está NA TELA, não só o que é dito:
   gente falando sem nada pra olhar é podcast.
4. **A entrega.** Entregue o que o gancho prometeu, explicitamente, e diga que está entregando:
   "esse é o prompt, tá na descrição".
5. **O fechamento.** Um pedido. Não três.

## O que entregar

- os dois melhores ganchos com o painel de nota
- o roteiro, bloco por bloco, com `[NA TELA: ...]` em todos
- a duração estimada a 150 palavras por minuto
- uma linha dizendo qual fórmula o gancho vencedor usou e por que ela serve pra essa ideia

## A trava

Nada aqui publica. A skill escreve e você publica. Toda resposta termina num bloco pra copiar, e a
última linha de toda rodada é a pergunta: **manda ou muda?**
