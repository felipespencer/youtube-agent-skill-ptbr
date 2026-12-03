#!/usr/bin/env python3
"""retention.py - lê o export de retenção de público do YouTube Studio e acha os vazamentos.

    python retention.py retencao.csv
    python retention.py retencao.csv --duration 600                      # duração em segundos
    python retention.py retencao.csv --transcript transcricao.srt        # diz o que você falava em cada queda
    python retention.py retencao.csv --json

Como pegar o arquivo: Studio -> o vídeo -> Análises -> Engajamento -> gráfico de retenção de
público -> ícone de baixar -> "Retenção de público". Duas colunas: a posição (porcentagem ou
segundos) e a porcentagem que ainda está assistindo.

Lê o CSV do Studio em português e em inglês: vírgula ou ponto decimal ("45,3" e "45.3"), separador
de vírgula ou ponto e vírgula, posição em porcentagem, segundos ou mm:ss.

Mostra três coisas, porque são três problemas com três consertos diferentes:
  VAZAMENTO DO GANCHO  quanto você perdeu nos primeiros 30 segundos
  QUEDAS               despencadas íngremes - um momento específico em que a pessoa saiu
  ESCORREGÃO           a perda constante no meio, que é ritmo

Com --transcript ele imprime o que você estava falando em cada queda, que é a única versão desse
relatório que dá pra usar sem ficar arrastando a barra do vídeo.
"""
import csv, io, json, os, re, sys

def num(cell):
    """Número de uma célula do Studio, com vírgula ou ponto decimal, mm:ss ou hh:mm:ss."""
    c = cell.strip().replace("%", "").replace(" ", "").replace(" ", "")
    if not c: return None
    if re.fullmatch(r"\d+(:\d{1,2}){1,2}([.,]\d+)?", c):
        p = c.replace(",", ".").split(":")
        return sum(float(x) * 60 ** i for i, x in enumerate(reversed(p)))
    if "," in c and "." in c:
        # o separador que vem por último é o decimal: 1.234,5 ou 1,234.5
        c = c.replace(".", "").replace(",", ".") if c.rfind(",") > c.rfind(".") else c.replace(",", "")
    elif "," in c:
        # 45,3 é decimal; 1,234 (exatamente três dígitos depois) é milhar
        c = c.replace(",", "") if re.fullmatch(r"-?\d{1,3}(,\d{3})+", c) else c.replace(",", ".")
    try: return float(c)
    except ValueError: return None

def load_csv(path):
    raw = open(path, encoding="utf-8-sig", errors="replace").read()
    first = next((l for l in raw.splitlines() if l.strip()), "")
    delim = ";" if first.count(";") > first.count(",") else ("\t" if "\t" in first else ",")
    rows = []
    for r in csv.reader(io.StringIO(raw), delimiter=delim):
        vals = [n for n in (num(c) for c in r) if n is not None]
        if len(vals) >= 2: rows.append((vals[0], vals[1]))
    return rows

def main():
    for st in (sys.stdout, sys.stderr):
        try: st.reconfigure(encoding="utf-8")
        except Exception: pass
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    tr = a[a.index("--transcript") + 1] if "--transcript" in a else None
    dur = float(a[a.index("--duration") + 1]) if "--duration" in a else None
    skip = {tr, a[a.index("--duration") + 1] if "--duration" in a else None}
    files = [x for x in a if not x.startswith("--") and x not in skip]
    if not files or not os.path.exists(files[0]): print(__doc__); sys.exit(1)
    rows = load_csv(files[0])
    if len(rows) < 8: print("não consegui ler pelo menos 8 pontos desse csv"); sys.exit(1)
    xs = [r[0] for r in rows]; ys = [r[1] for r in rows]
    # export em fração (0,45) em vez de porcentagem (45)
    if max(ys) <= 1.5: ys = [y * 100 for y in ys]
    # posição em fração (0 a 1) vira porcentagem
    if max(xs) <= 1.0001: xs = [x * 100 for x in xs]
    rows = list(zip(xs, ys))
    pct_axis = max(xs) <= 100.5
    def at(x): return (x / 100.0 * dur) if (pct_axis and dur) else x
    start = ys[0] or 100.0
    # GANCHO: os primeiros 30 segundos, ou os primeiros 10% quando o eixo é porcentagem e não há duração
    cutoff = 30.0 if not pct_axis else (30.0 / dur * 100 if dur else 10.0)
    hook_end = min((y for x, y in rows if x <= cutoff), default=start)
    hook_leak = start - hook_end
    drops = []
    for i in range(1, len(rows)):
        d = ys[i - 1] - ys[i]
        span = xs[i] - xs[i - 1] or 1
        drops.append((d / span, xs[i - 1], xs[i], d))
    drops.sort(reverse=True)
    cliffs = [{"from": round(a1, 2), "to": round(b1, 2), "lost": round(d, 2),
               "at_seconds": round(at(a1), 1) if (not pct_axis or dur) else None}
              for _, a1, b1, d in drops[:5] if d > 0.8]
    mid = [rate for rate, x0, _, _ in drops if x0 > cutoff]
    slide = sum(mid) / len(mid) if mid else 0
    said = {}
    if tr and os.path.exists(tr):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-edit"))
        from deadair import load as load_cues
        cues = load_cues(tr)
        for c in cliffs:
            if c["at_seconds"] is None: continue
            t = c["at_seconds"]
            near = [q[2] for q in cues if q[0] <= t + 4 and q[1] >= t - 4]
            said[str(c["from"])] = " ".join(near)[:140]
    out = {"points": len(rows), "start": start, "hook_leak": round(hook_leak, 2),
           "end": ys[-1], "cliffs": cliffs, "slide_per_unit": round(slide, 3), "said": said}
    if as_json: print(json.dumps(out, indent=1, ensure_ascii=False)); return
    unit = "% do vídeo" if pct_axis else "s"
    print(f"\n  {files[0]}   {len(rows)} pontos   {ys[0]:.1f}% -> {ys[-1]:.1f}%\n")
    verdict = "saudável" if hook_leak < 25 else "vazando" if hook_leak < 40 else "grave"
    print(f"  VAZAMENTO DO GANCHO   {hook_leak:.1f}% perdidos na abertura   [{verdict}]")
    print( "                        abaixo de 25 é saudável. Conserte a primeira frase antes de qualquer coisa.\n")
    print("  QUEDAS               os momentos em que a pessoa saiu de verdade")
    for c in cliffs:
        where = f"{c['at_seconds']:.0f}s" if c["at_seconds"] is not None else f"{c['from']}{unit}"
        print(f"    -{c['lost']:5.1f}%  em {where:>10}" + (f"   \"{said.get(str(c['from']),'')}\"" if said else ""))
    if not cliffs: print("    nenhuma mais íngreme que 0,8% - a perda é toda escorregão, não momento")
    if pct_axis and not dur: print("    (passe --duration em segundos pra ver as quedas em segundos)")
    print(f"\n  ESCORREGÃO           {slide:.3f}% por unidade no meio")
    print( "                        escorregão constante é ritmo, não conteúdo. Corte o meio, não reescreva.\n")

if __name__ == "__main__":
    main()
