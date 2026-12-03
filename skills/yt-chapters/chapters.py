#!/usr/bin/env python3
"""chapters.py - capítulos de YouTube a partir de uma transcrição com tempo.

    python chapters.py transcricao.srt            # ou .vtt / .json do whisper
    python chapters.py transcricao.srt --target 8 --json

Imprime um bloco pronto pra colar na descrição. As regras do próprio YouTube são conferidas aqui,
não supostas: a lista começa em 00:00, tem pelo menos três itens e cada capítulo tem pelo menos 10
segundos. Um bloco que quebra qualquer uma delas simplesmente não vira capítulo, e ninguém avisa.

As divisões saem das pausas que você fez de verdade entre as partes, pesadas pelo tamanho da pausa
e por quanto o vocabulário muda de um lado pro outro. É um rascunho pra você renomear, não um
resumo. Entende português e inglês.
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-edit"))
from deadair import load, parse_ts  # noqa: E402  (mesmo leitor, uma implementação só)

STOP = set((
    # en
    "the a an of for to in on and or is are was were be been with this that it as at by from "
    "you your i my we our they them he she but so if then than there here what which who how "
    "when where why not no yes do does did just really very like about into over out up down "
    "can could will would should have has had get got make made go going went one two "
    # pt (só importam as de 4 letras ou mais, mas a lista fica completa)
    "para pela pelo pelas pelos como mais isso isto essa esse este esta essas esses estas estes "
    "aqui então quando onde porque sobre entre depois antes ainda também muito muita muitos "
    "muitas você vocês nosso nossa nossos nossas eles elas dele dela deles delas tudo nada cada "
    "mesmo mesma outra outro outras outros fazer feito pode podem poder vamos está estão estou "
    "estava estavam eram foram seja sendo assim agora tipo coisa coisas gente sabe aquele aquela "
    "aquilo umas qual quais quem quero queria acho achei tava tinha tenho temos ter têm bem "
    "seus suas meus minhas daqui dessa desse disso nessa nesse nisso naquele numa pra pras pros "
    "mas nem até uma num dum duma vai vou vão foi fui ser são era sim não lá cá aí já só ainda "
    "porque pois tão tanto tanta todo toda todos todas algum alguma alguns algumas fala falar "
    "falei olha olhar né beleza certo então vez vezes deu dar dá"
).split())

def keywords(text):
    return {w for w in re.findall(r"[^\W\d_][\w'-]{3,}", text.lower()) if w not in STOP}

def mmss(t):
    t = int(t); h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

def main():
    for st in (sys.stdout, sys.stderr):
        try: st.reconfigure(encoding="utf-8")
        except Exception: pass
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    target = int(a[a.index("--target") + 1]) if "--target" in a else 7
    a = [x for x in a if not x.startswith("--") and not x.isdigit()]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    cues = load(a[0])
    if len(cues) < 6: print("poucas falas pra dividir em capítulos"); sys.exit(1)
    dur = cues[-1][1]
    cand = []
    for i in range(1, len(cues)):
        gap = cues[i][0] - cues[i - 1][1]
        before = " ".join(c[2] for c in cues[max(0, i - 12):i])
        after = " ".join(c[2] for c in cues[i:i + 12])
        kb, ka = keywords(before), keywords(after)
        shift = 1 - (len(kb & ka) / len(kb | ka)) if (kb | ka) else 0
        cand.append((gap * 1.6 + shift * 3.2, cues[i][0], i))
    cand.sort(reverse=True)
    picked, MIN = [0.0], 10.0
    for _, t, i in cand:
        if len(picked) >= target: break
        if all(abs(t - p) >= MIN for p in picked) and dur - t >= MIN:
            picked.append(t)
    picked.sort()
    chapters = []
    for n, t in enumerate(picked):
        end = picked[n + 1] if n + 1 < len(picked) else dur
        text = " ".join(c[2] for c in cues if c[0] >= t and c[1] <= end)
        kw = [w for w in keywords(text)]
        kw.sort(key=lambda w: -text.lower().count(w))
        title = " ".join(w.capitalize() for w in kw[:3]) or "Parte"
        chapters.append({"start": round(t, 2), "label": mmss(t), "draft_title": title,
                         "seconds": round(end - t, 2)})
    ok = len(chapters) >= 3 and chapters[0]["start"] == 0 and all(c["seconds"] >= MIN for c in chapters)
    if as_json:
        print(json.dumps({"valid": ok, "chapters": chapters}, indent=1, ensure_ascii=False)); return
    print()
    for c in chapters: print(f"  {c['label']} {c['draft_title']}")
    print(f"\n  {len(chapters)} capítulos"
          f"{'' if ok else '  -- INVÁLIDO: o YouTube exige 3 ou mais, o primeiro em 00:00 e 10 s no mínimo cada'}")
    print("  Renomeie todas as linhas antes de colar. Isso são as palavras do assunto, não as suas.\n")

if __name__ == "__main__":
    main()
