---
name: yt-viral
description: >-
  Acha o que está funcionando de verdade no nicho da pessoa no YouTube e
  ordena pelo quanto cada vídeo superou o próprio canal, dizendo a fórmula.
  Use para "o que tá funcionando agora", "acha os vídeos virais do meu
  nicho", "por que esse estourou", pesquisa de concorrente, ou arquivo de
  referências. Also for "what's working right now", "find viral videos in my
  niche", "why did this blow up".
---

# yt-viral

Visualização bruta mede tamanho de canal, não ideia. Isto ordena pelo **múltiplo sobre a mediana do
próprio canal**, que é a única versão da pergunta que fala do vídeo.

```bash
python swipe.py coletados.json --min 2.0
```

(No Mac e no Linux pode ser `python3`.)

## Coletando a entrada

Você precisa de pelo menos **quatro vídeos por canal**, senão mediana não quer dizer nada, e a
ferramenta pula o canal e avisa. Colete como a pessoa preferir: `yt-dlp --flat-playlist -J` no
endereço do canal é o mais rápido, a página pública serve, uma lista feita à mão serve.

```json
[{"channel":"...","title":"...","views":412000,"url":"...","duration":613}]
```

**Leia, não raspe.** Só listagens públicas, nunca sessão logada, nunca a senha da pessoa.

## Lendo a saída

O múltiplo é o sinal. A linha da fórmula é um julgamento sobre o TÍTULO, comparado com [as 21
fórmulas](../yt-script/hooks.json) em português ou inglês. Não explica por que o vídeo funcionou, e
você tem que dizer isso quando apresentar.

O que entregar: os cinco melhores com o múltiplo, a fórmula de cada um e a UMA coisa de estrutura
que eles têm em comum. Depois a linha difícil: qual deles a pessoa conseguiria fazer esta semana, na
voz dela, com o que ela tem.

## A trava

Nada aqui publica. A skill escreve e você publica. Toda resposta termina num bloco pra copiar, e a
última linha de toda rodada é a pergunta: **manda ou muda?**
