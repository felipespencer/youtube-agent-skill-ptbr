#!/usr/bin/env python3
"""deadair.py - lista de cortes a partir de uma transcrição com tempo.

    python deadair.py transcricao.srt            # ou .vtt, ou .json do whisper
    python deadair.py transcricao.srt --floor 0.35 --json

Acha três coisas e imprime os cortes numa lista, em ordem de tempo:
  SILÊNCIO  buraco entre falas maior que o piso
  MULETA    trecho que é só muleta ("é...", "tipo", "né", "então", "um", "so yeah")
  REPETE    frase recomeçada - o segundo take da mesma abertura

Entende português e inglês.

O QUE NÃO FAZ. Não corta o arquivo. Imprime a lista, o total que sairia e a duração final, e você
aplica no editor que usar. Nada aqui mexe na mídia.
"""
import json, os, re, sys

FILLER_ONLY = re.compile(
    r"^[\s,.!?…-]*(("
    # en
    r"um+|uh+|er+|ah+|so|okay|ok|right|yeah|like|anyway|basically|actually|you know|i mean|"
    r"let me see|hold on|"
    # pt
    r"[eé]+h*|ã+h*|ah+n*|hum+|hm+|tipo|né|então|aí|enfim|basicamente|na verdade|sabe|tá|"
    r"beleza|assim|certo|bom|bem|olha|pera|peraí|calma|deixa eu ver|e aí|e tal|sei lá|"
    r"vamos lá|bora"
    r")[\s,.!?…-]*)+$", re.I)

def parse_ts(s):
    s = s.strip().replace(",", ".")
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2]) if len(p) == 3 else int(p[0]) * 60 + float(p[1])

def load(path):
    raw = open(path, encoding="utf-8-sig", errors="replace").read()
    if path.endswith(".json"):
        d = json.loads(raw)
        segs = d.get("segments", []) if isinstance(d, dict) else d
        return [(float(s["start"]), float(s["end"]), (s.get("text") or "").strip()) for s in segs]
    cues, cur = [], None
    for line in raw.splitlines():
        m = re.match(r"\s*(\d[\d:.,]+)\s*-->\s*(\d[\d:.,]+)", line)
        if m:
            cur = [parse_ts(m.group(1)), parse_ts(m.group(2)), []]
            cues.append(cur)
        elif cur is not None and line.strip() and not line.strip().isdigit():
            cur[2].append(line.strip())
    return [(a, b, " ".join(t)) for a, b, t in cues if t]

def norm(t): return re.sub(r"[^\w ]", "", t.lower()).split()

def main():
    for st in (sys.stdout, sys.stderr):
        try: st.reconfigure(encoding="utf-8")
        except Exception: pass
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    floor = float(a[a.index("--floor") + 1]) if "--floor" in a else 0.45
    a = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    cues = load(a[0])
    if not cues: print("nenhuma fala achada - é srt, vtt ou json do whisper?"); sys.exit(1)
    dur = cues[-1][1]
    cuts = []
    for i, (s, e, t) in enumerate(cues):
        if FILLER_ONLY.match(t):
            cuts.append({"kind": "MULETA", "start": s, "end": e, "why": t.strip()[:48]})
        if i:
            gap = s - cues[i - 1][1]
            if gap > floor:
                keep = floor / 2
                cuts.append({"kind": "SILÊNCIO", "start": round(cues[i - 1][1] + keep, 3),
                             "end": round(s - keep, 3), "why": f"buraco de {gap:.2f}s"})
        # O recomeço é comparado com a última fala de verdade, não com o trecho anterior literal:
        # quase todo retake tem um "é..." entre as duas tentativas.
        if t.strip() and not FILLER_ONLY.match(t):
            j = i - 1
            while j >= 0 and (FILLER_ONLY.match(cues[j][2]) or not cues[j][2].strip()): j -= 1
            if j >= 0:
                a1, b1 = norm(cues[j][2])[:5], norm(t)[:5]
                if len(a1) >= 3 and a1 == b1:
                    cuts.append({"kind": "REPETE", "start": cues[j][0], "end": cues[j][1],
                                 "why": f'recomeço de "{" ".join(a1)}"'})
    cuts = [c for c in cuts if c["end"] > c["start"]]
    cuts.sort(key=lambda c: c["start"])
    removed = sum(c["end"] - c["start"] for c in cuts)
    if as_json:
        print(json.dumps({"source": a[0], "duration": dur, "cuts": cuts,
                          "removed": round(removed, 3), "out": round(dur - removed, 3)},
                         indent=1, ensure_ascii=False)); return
    print(f"\n  {a[0]}   {dur:.2f}s de entrada, {len(cues)} falas, piso de silêncio {floor}s\n")
    for c in cuts:
        print(f"    {c['kind']:<8} {c['start']:8.2f} -> {c['end']:8.2f}   {c['end']-c['start']:5.2f}s   {c['why']}")
    print(f"\n  {len(cuts)} cortes, {removed:.2f}s fora, {dur - removed:.2f}s no final "
          f"({removed / dur * 100:.1f}% mais curto)\n")

if __name__ == "__main__":
    main()
