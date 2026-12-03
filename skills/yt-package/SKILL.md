---
name: yt-package
description: >-
  Escreve e confere título e thumbnail de um vídeo de YouTube como um par,
  checando corte de tamanho, repetição e palavra vaga antes de publicar. Use
  para "ideias de título", "como eu chamo esse vídeo", "texto da thumb", "meu
  CTR tá ruim", embalagem, ou para renomear um vídeo que já existe. Also for
  "title ideas", "thumbnail text", "my CTR is bad".
---

# yt-package

Título e thumbnail são UMA peça. Escrever separado é o motivo de a maioria das embalagens falhar: a
thumb repete o título, e metade da área de clique diz a mesma coisa duas vezes.

```bash
python title.py --title "..." --thumb "A IA FEZ"
python title.py titulos.txt            # um por linha, em ordem
```

(No Mac e no Linux pode ser `python3`.) Entende português e inglês.

## Antes de escrever

1. Leia `~/.claude/youtube/voice.md` se existir. É o perfil de voz da pessoa: como ela fala na
   câmera, as palavras que nunca usa, com quem está falando, o que não vai afirmar. Se não existir,
   peça **três vídeos dela**, leia ou transcreva, deduza a voz e escreva o arquivo.
2. Nunca invente número, resultado ou fonte. Se um número deixaria mais forte e você não tem,
   pergunte ou escreva sem ele.

## Regras que a ferramenta cobra, e por quê

- **60 caracteres** é onde a busca no computador corta, **40** é o feed do celular. As duas
  aparecem porque falham diferente: no computador some o fim, no celular pode sumir o assunto.
- **A thumb não repete o título.** Palavras diferentes, mesma promessa.
- **No máximo três palavras na thumb.** No tamanho do feed a quarta vira borrão.
- **Um número, um nome ou uma data** ganha de qualquer adjetivo. "Insano", "absurdo" e "incrível"
  não dizem nada.
- **Duas palavras em maiúscula é o teto** antes de parecer spam.

## Escreva dez, fique com dois

Gere dez títulos, passe todos pelo `title.py` e mostre os três melhores com a nota e o problema de
cada um. Para o vencedor, escreva o briefing da thumb: a expressão, o enquadramento, as três
palavras e o que o fundo precisa fazer pra manter contraste no tamanho do feed.

## A trava

Nada aqui publica. A skill escreve e você publica. Toda resposta termina num bloco pra copiar, e a
última linha de toda rodada é a pergunta: **manda ou muda?**
