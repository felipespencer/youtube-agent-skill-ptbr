---
name: yt-edit
description: >-
  Transforma a transcrição de uma gravação crua numa lista de cortes:
  silêncio, muleta ("é...", "tipo", "né") e frase recomeçada, com tempo. Use
  para "edita isso", "corta os silêncios", "deixa mais enxuto", "eu enrolei",
  ou qualquer pedido de encurtar gravação a partir da transcrição. Also for
  "cut the dead space", "tighten this video".
---

# yt-edit

Uma lista de cortes a partir de uma transcrição com tempo. Ela imprime os cortes. Você aplica.

```bash
python deadair.py transcricao.srt              # srt, vtt ou json do whisper
python deadair.py transcricao.srt --floor 0.35 --json
```

(No Mac e no Linux pode ser `python3`.) Entende português e inglês.

Ainda não tem transcrição? Peça uma ou faça antes: `whisper`, `faster-whisper` (com
`language="pt"`) ou a legenda automática que o YouTube gera num upload não listado servem. Não
chute tempo.

## O que acha

- **SILÊNCIO** - buracos maiores que o piso, cortados pelo MEIO pra os dois lados ficarem com um
  respiro. Cortar colado na fala é o que deixa o take apertado com cara de sufoco.
- **MULETA** - trechos que são só "é...", "ãh", "tipo", "né", "então", "aí", "sabe", "enfim".
- **REPETE** - frase recomeçada. Comparada com a última fala de verdade, não com o trecho anterior,
  porque quase todo retake tem um "é..." entre as duas tentativas.

## O que não faz

Não mexe na mídia. Não opina sobre imagem de cobertura. Um corte de 40% no relatório é 40% da FALA,
e se o vídeo tem uma demonstração longa em silêncio esse número está errado. Confira contra o vídeo
antes de confiar na duração final.

## A trava

Nada aqui publica. A skill escreve e você publica. Toda resposta termina num bloco pra copiar, e a
última linha de toda rodada é a pergunta: **manda ou muda?**
