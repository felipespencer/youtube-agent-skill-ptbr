---
name: yt-retention
description: >-
  Lê o export de retenção de público do YouTube Studio, acha onde as pessoas
  saem de verdade e diz o que mudar. Use para "por que param de assistir",
  "minha retenção tá ruim", um gráfico ou CSV de retenção colado, ou "arruma
  meu ritmo". Also for "why do people stop watching", "my retention is bad".
---

# yt-retention

O gráfico de retenção é o único retorno honesto que o YouTube dá. Quase ninguém exporta.

```bash
python retention.py retencao.csv --duration 600
python retention.py retencao.csv --duration 600 --transcript transcricao.srt
```

(No Mac e no Linux pode ser `python3`.) `--duration` é a duração do vídeo em segundos; sem ela as
quedas saem em porcentagem do vídeo.

Como pegar o arquivo: Studio -> o vídeo -> Análises -> Engajamento -> gráfico de retenção de
público -> ícone de baixar -> "Retenção de público". O leitor aceita o CSV do Studio em português
(vírgula decimal, ponto e vírgula) e em inglês.

## Três problemas diferentes

- **VAZAMENTO DO GANCHO** - o que se perde nos primeiros 30 segundos. Abaixo de 25% é saudável. É
  sempre a primeira coisa a consertar, e é sempre o roteiro dos primeiros 15 segundos, nunca a
  edição.
- **QUEDAS** - despencadas íngremes. Uma queda é um momento: mudança de assunto sem aviso, merchan,
  preparação comprida. Com `--transcript` a ferramenta imprime o que estava sendo dito ali, e é isso
  que torna o relatório útil em vez de curioso.
- **ESCORREGÃO** - a perda constante no meio. Escorregão é ritmo. O conserto é cortar, não
  reescrever.

## O que entregar

Diga o maior vazamento e uma mudança pra ele. Não uma lista de cinco. Depois, só se pedirem, o
resto. Se o gancho está saudável e o escorregão é baixo, diga que o vídeo está bom e o problema é a
embalagem: mande para o `/yt-package`.

## A trava

Nada aqui publica. A skill escreve e você publica. Toda resposta termina num bloco pra copiar, e a
última linha de toda rodada é a pergunta: **manda ou muda?**
