---
name: yt-chapters
description: >-
  Escreve os capítulos de um vídeo do YouTube a partir da transcrição,
  conferidos contra as regras do próprio YouTube pra aparecerem de verdade.
  Use para "põe capítulos", "minutagem", "divide esse vídeo em partes". Also
  for "add chapters", "timestamps".
---

# yt-chapters

```bash
python chapters.py transcricao.srt --target 8
```

(No Mac e no Linux pode ser `python3`.) Entende português e inglês.

## As regras, que não são opcionais

Uma lista de capítulos que quebra qualquer uma delas não vira capítulo nenhum: o bloco fica parado
na descrição sem fazer nada.

- O primeiro item tem que ser **00:00**.
- Tem que ter **pelo menos três**.
- Cada um tem **pelo menos 10 segundos**.

A ferramenta confere as três e avisa quando a lista é inválida, em vez de deixar você colar.

## Renomeie todas as linhas

O `chapters.py` acha bem as DIVISÕES: pesa as pausas que você fez de verdade pelo quanto o
vocabulário muda de um lado pro outro. Os títulos que ele solta são as palavras do assunto, e são
rascunho. Um capítulo chamado "Thumbs Títulos Embalagem" é marcador de lugar. Reescreva cada um como
a promessa daquela parte, na voz da pessoa, em três a cinco palavras.

Capítulo também diagnostica retenção: se uma parte não cabe num nome de cinco palavras, ou são duas
partes ou é enchimento.

## A trava

Nada aqui publica. A skill escreve e você publica. Toda resposta termina num bloco pra copiar, e a
última linha de toda rodada é a pergunta: **manda ou muda?**
