#!/usr/bin/env python3
"""swipe.py - ordena vídeos coletados por quanto cada um superou o PRÓPRIO canal, e diz a fórmula.

    python swipe.py coletados.json
    python swipe.py coletados.json --min 2.0 --json

A entrada é uma lista que você coletou, um objeto por vídeo:

    [{"channel":"Algum Canal","title":"...","views":412000,"url":"...","duration":613}, ...]

Visualização bruta mede tamanho de canal, não ideia. 400 mil num canal de 2 milhões de inscritos é
uma terça-feira normal; 400 mil num canal cuja mediana é 30 mil é o que vale estudar. Por isso cada
vídeo vira um MÚLTIPLO DA MEDIANA DO PRÓPRIO CANAL, e isso precisa de pelo menos quatro vídeos por
canal pra significar alguma coisa. A ferramenta avisa quando não tem, em vez de ordenar ruído.

A fórmula vem de skills/yt-script/hooks.json, comparada com o TÍTULO, em português ou inglês. É um
julgamento sobre as palavras na tela, não uma explicação de por que o vídeo funcionou.
"""
import json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "..", "yt-script", "hooks.json"), encoding="utf-8"))["hooks"]

def classify(title):
    scored = []
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, title, re.I))
        if n: scored.append((n, f["name"]))
    scored.sort(reverse=True)
    return scored[0][1] if scored else "Sem fórmula"

def main():
    for st in (sys.stdout, sys.stderr):
        try: st.reconfigure(encoding="utf-8")
        except Exception: pass
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    lo = float(a[a.index("--min") + 1]) if "--min" in a else 1.5
    files = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not files or not os.path.exists(files[0]): print(__doc__); sys.exit(1)
    rows = json.load(open(files[0], encoding="utf-8-sig"))
    if isinstance(rows, dict): rows = rows.get("videos", [])
    by = {}
    for r in rows: by.setdefault(r.get("channel", "?"), []).append(r)
    out, thin = [], []
    for ch, vids in by.items():
        views = [float(v.get("views", 0) or 0) for v in vids]
        med = statistics.median(views) if views else 0
        if len(vids) < 4:
            thin.append((ch, len(vids)))
            continue
        for v in vids:
            m = (float(v.get("views", 0) or 0) / med) if med else 0
            out.append({"channel": ch, "title": v.get("title", ""), "views": int(v.get("views", 0) or 0),
                        "median": int(med), "multiple": round(m, 2),
                        "formula": classify(v.get("title", "")), "url": v.get("url", "")})
    out = [r for r in out if r["multiple"] >= lo]
    out.sort(key=lambda r: -r["multiple"])
    if as_json:
        print(json.dumps({"outliers": out, "skipped_thin_channels": thin}, indent=1, ensure_ascii=False)); return
    print(f"\n  {len(rows)} vídeos de {len(by)} canais, fora da curva a partir de {lo}x\n")
    for r in out[:25]:
        v, md = f"{r['views']:,}".replace(",", "."), f"{r['median']:,}".replace(",", ".")
        print(f"    {r['multiple']:5.2f}x  {v:>11}  vs {md:>11} mediana   {r['channel'][:22]:<22} {r['title'][:52]}")
        print(f"            {r['formula']}")
    if not out: print("    nada passou do corte - colete mais por canal ou baixe o --min")
    if thin:
        print(f"\n  pulei {len(thin)} canal(is) com menos de 4 vídeos coletados - mediana de um ou")
        print( "  dois vídeos não é mediana: " + ", ".join(f"{c} ({n})" for c, n in thin[:6]))
    counts = {}
    for r in out: counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    if counts:
        print("\n  fórmulas entre os fora da curva")
        for f, n in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"    {n:2d}x  {f}")
    print()

if __name__ == "__main__":
    main()
