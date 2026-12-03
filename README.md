# YouTube agent skill em português

Onze skills do Claude para cuidar de um canal do YouTube, adaptadas para quem grava em português.
De graça, MIT, sem cadastro, sem chave de API, nada pra conectar.

É uma adaptação do [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) do
Jake Schincariol. O método e a estrutura são dele. O que mudou aqui:

- **Os seis scripts entendem português.** No original, a nota de gancho, a detecção de muleta, os
  capítulos e o conferidor de título funcionam por listas de palavras em inglês (`you`, `why`,
  `nobody`, `um`, `basically`…). Uma frase em português perdia pontos só por estar em português, e
  "tipo", "né" e "então" passavam batido. Agora as listas têm as duas línguas. Na mesma frase dita
  nas duas línguas, a nota ficava 39 em português e 52 em inglês; agora fica 53 e 52.
- **As 21 fórmulas de gancho** ganharam nome, exemplo e padrões em português ("todo mundo fala…",
  "vou te mostrar", "se você…", "ninguém sabe…").
- **O leitor de retenção lê o CSV do Studio em português.** Lá a porcentagem vem com vírgula
  decimal ("45,3"), e o original lia 453. Também aceita ponto e vírgula como separador e posição em
  mm:ss.
- **Acentos.** O original apagava toda letra fora de a–z antes de comparar palavras ("edição" virava
  "edi o"). Agora não.
- **Instruções, mensagens e o modelo de voz em português.** Os gatilhos continuam reconhecendo os
  pedidos em inglês.
- Um erro corrigido de quebra: o `.json` do whisper em formato de lista travava o leitor de
  transcrição.

Tudo continua funcionando em inglês.

**Nada é publicado até você publicar.** As skills escrevem. Você sobe.

## Instalar

Cole isto no Claude:

```
https://github.com/felipespencer/youtube-agent-skill-ptbr

Instala essa skill e confere se o /yt-script funciona.
```

Ou faça na mão, no Claude Code:

```bash
git clone https://github.com/felipespencer/youtube-agent-skill-ptbr.git
cp -r youtube-agent-skill-ptbr/skills/yt-* ~/.claude/skills/
```

Ou como plugin:

```
/plugin marketplace add felipespencer/youtube-agent-skill-ptbr
/plugin install youtube-agent-ptbr
```

Para usar só num projeto, copie as mesmas pastas para `.claude/skills/` do repositório. Sem Claude
Code? Cole qualquer `SKILL.md` no começo de uma conversa e ela vira um modo. Você perde os seis
scripts, que são o principal do `/yt-script`, do `/yt-retention` e do `/yt-edit`, mas o resto
funciona.

Depois gaste dez minutos no [`templates/voice.md`](templates/voice.md). Copie para
`~/.claude/youtube/voice.md` e preencha, ou mande três vídeos seus pro Claude e diga "escreve meu
voice.md a partir desses". Toda skill lê esse arquivo. Aqui ele importa mais que em qualquer lugar,
porque você vai ter que falar as palavras em voz alta.

## As onze

| comando | o que faz |
| --- | --- |
| `/yt-script` | Uma ideia vira roteiro. Cinco ganchos a partir de [21 fórmulas](skills/yt-script/hooks.json), com nota, e o roteiro falado com os pontos de retenção marcados. |
| `/yt-package` | Título e thumb como um par, conferidos quanto a corte de tamanho, repetição e palavra vaga. |
| `/yt-edit` | Uma transcrição vira lista de cortes: silêncio, muleta, frase recomeçada, com tempo. |
| `/yt-comment` | Os comentários separados em quatro pilhas e as respostas na sua voz. Diz qual fixar. |
| `/yt-plan` | Uma semana do tamanho das horas que você tem. Uma âncora, um barato, três Shorts. |
| `/yt-viral` | O que funciona no seu nicho, ordenado pelo múltiplo sobre a mediana do próprio canal. |
| `/yt-retention` | O export de retenção lido direito: vazamento do gancho, quedas, escorregão, e o que mudar. |
| `/yt-shorts` | Os Shorts que já estão dentro de um vídeo longo, com uma primeira frase nova pra cada. Serve pra Reels e TikTok. |
| `/yt-seo` | A descrição, as tags que valem a pena e as três buscas que o vídeo deveria ganhar. |
| `/yt-chapters` | Capítulos a partir da transcrição, conferidos contra as regras do YouTube pra aparecerem. |
| `/yt-audit` | O canal inteiro, terminando em UM conserto em vez de vinte. |

## Os seis scripts

Rodam num Python 3 limpo, sem nenhuma dependência. São o motivo de as skills não serem só prompt.
No Windows o comando costuma ser `python`; no Mac e no Linux, `python3`.

```bash
python skills/yt-script/hookscore.py --hook "uma frase"           # painel de 5 notas do gancho
python skills/yt-package/title.py --title "..." --thumb "..."     # conferidor de título + thumb
python skills/yt-edit/deadair.py transcricao.srt                  # lista de cortes
python skills/yt-chapters/chapters.py transcricao.srt             # capítulos conferidos
python skills/yt-retention/retention.py retencao.csv --duration 600   # onde saíram, e por quê
python skills/yt-viral/swipe.py coletados.json --min 2.0          # fora da curva pelo múltiplo do canal
```

## As letras miúdas

**Não publica.** A API do YouTube permitiria, com o seu login. Não foi feito aqui: toda skill
termina num bloco pra copiar e na pergunta "manda ou muda?". Desconfie de qualquer coisa que diga
que toca o seu canal sozinha.

**O `hookscore.py` é palpite, não previsão.** O original foi calibrado contra 74 ganchos reais de
vídeos curtos em inglês. Separa bem gancho ruim de propósito de gancho real, e quase nada os
acertos de um criador dos erros dele mesmo. **As listas em português foram traduzidas, não
calibradas contra vídeos brasileiros.** Nota baixa é motivo pra olhar de novo; nota alta não é
promessa.

**A fórmula fala das palavras, não do resultado.** Quando o `/yt-viral` diz que um título usou "O
Número", é um julgamento sobre o título que dá pra ver, não uma explicação de por que o vídeo teve
as visualizações.

**O `/yt-viral` lê, não raspa.** Só listagens públicas. Nunca entra com a sua conta e nunca mexe na
sua senha.

**Tag quase não importa**, e o pacote diz isso em vez de vender gerador de tag.

**Nada inventa número.** Se a skill quer um dado que não tem, pergunta ou escreve sem ele.

## In English

A Portuguese (pt-BR) adaptation of
[Jake Schincariol's youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill).
The six Python tools now score and parse Portuguese as well as English (hook panel, filler and
retake detection, chapter keywords, title linter, the 21 hook formulas), read Portuguese YouTube
Studio retention exports (decimal commas, semicolon CSVs, mm:ss), and keep accented words intact.
Skill instructions and tool output are in Portuguese; English requests and English text still work.

## Licença

MIT, a mesma do original. O aviso de copyright do Jake fica na [LICENSE](LICENSE), junto com o da
adaptação.
