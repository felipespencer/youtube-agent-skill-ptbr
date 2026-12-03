#!/usr/bin/env python3
"""title.py - confere título e thumbnail de um vídeo como um par, antes de publicar.

    python title.py --title "..." --thumb "A IA FEZ"
    python title.py titulos.txt            # um por linha, em ordem
    python title.py --title "..." --json

A unidade é o par, não o título. Título que repete o texto da thumb desperdiça metade da área de
clique, e esse é o erro mais comum que isso pega.

Tamanho: o YouTube corta perto de 60 caracteres na busca do computador e perto de 40 no feed do
celular. Os dois aparecem porque são falhas diferentes: no computador some o fim, no celular pode
sumir o assunto. Entende português e inglês.
"""
import json, re, sys, os

DESKTOP, MOBILE, HARD = 60, 40, 100
VAGUE = {
    # en
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "ultimate", "best", "powerful",
    "secret", "revolutionary", "mindblowing", "epic", "perfect", "complete", "everything",
    # pt
    "incrível", "incríveis", "insano", "insana", "absurdo", "absurda", "surreal", "bizarro",
    "enorme", "gigante", "definitivo", "definitiva", "melhor", "poderoso", "poderosa", "segredo",
    "revolucionário", "revolucionária", "épico", "épica", "perfeito", "perfeita", "completo",
    "completa", "tudo", "sensacional", "inacreditável", "brabo", "braba", "top", "monstro",
}
STOP = {
    # en
    "the", "a", "an", "of", "for", "to", "in", "on", "and", "or", "is", "are", "with", "your",
    "you", "my", "i", "this", "that", "it", "how", "what", "why",
    # pt
    "o", "os", "as", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das", "para", "pra",
    "em", "no", "na", "nos", "nas", "e", "ou", "é", "com", "seu", "sua", "seus", "suas", "você",
    "vc", "meu", "minha", "eu", "esse", "essa", "isso", "este", "esta", "isto", "como", "que",
    "por", "porque", "qual", "se", "ao", "à", "aos", "às", "num", "numa",
}

def words(t): return re.findall(r"[\w']+", t.lower())

def check(title, thumb=None):
    t = title.strip()
    n = len(t)
    issues, good = [], []
    if n > HARD: issues.append(("tamanho", f"{n} caracteres - o limite do YouTube é {HARD}"))
    elif n > DESKTOP: issues.append(("tamanho", f"{n} caracteres - a busca no computador corta perto de {DESKTOP}"))
    else: good.append(f"{n} caracteres, dentro do corte de {DESKTOP} do computador")
    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("celular", f'no feed do celular aparece mais ou menos "{head}..." - confira se o assunto sobrevive'))
    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(caps) > 2: issues.append(("gritando", f"{len(caps)} palavras em maiúscula - duas é o teto antes de parecer spam"))
    elif caps: good.append(f"{len(caps)} palavra em maiúscula pra dar ênfase")
    v = [w for w in words(t) if w in VAGUE]
    if v: issues.append(("vago", f"{', '.join(sorted(set(v)))} - troque por um número, um nome ou uma data"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums: good.append(f"tem um número concreto ({', '.join(nums[:3])})")
    else: issues.append(("sem-número", "sem número, data ou nome - a correção que mais funciona sozinha"))
    if t.endswith("?"): good.append("pergunta aberta no título")
    front = [w for w in words(t)[:3] if w not in STOP]
    if not front: issues.append(("começo", "as três primeiras palavras são enchimento - traga o assunto pra frente"))
    if thumb:
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        if shared:
            issues.append(("repetido", f"a thumb repete o título em {', '.join(sorted(shared))} - "
                                       "a thumb tem que dizer o que o título não diz"))
        else:
            good.append("thumb e título usam palavras diferentes")
        if len(words(thumb)) > 4:
            issues.append(("thumb-longa", f"{len(words(thumb))} palavras na thumb - três é o teto no tamanho do feed"))
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": n, "score": score, "issues": issues, "good": good}

def show(r):
    print(f'\n  "{r["title"]}"')
    print(f"  {r['chars']} caracteres   nota {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {k:<12} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    for st in (sys.stdout, sys.stderr):
        try: st.reconfigure(encoding="utf-8")
        except Exception: pass
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb)]
    elif a and os.path.exists(a[0]):
        rows = [check(l, thumb) for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1, ensure_ascii=False)); return
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
