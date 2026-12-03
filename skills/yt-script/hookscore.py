#!/usr/bin/env python3
"""hookscore.py - dá nota a um gancho de YouTube antes de você gastar um take nele.

Cinco propriedades, de 0 a 100 cada, e um veredito que é 60% a média e 40% a mais fraca. O peso da
mais fraca é de propósito: gancho com quatro propriedades fortes e uma morta vaza pela morta, e a
média esconde isso.

    python hookscore.py ganchos.txt            # um gancho por linha, em ordem
    python hookscore.py --hook "uma frase"     # nota de um só
    python hookscore.py --json ganchos.txt     # saída para máquina

Entende português e inglês. As listas de palavras das duas línguas ficam aqui embaixo.

O QUE ISSO DIZ E O QUE NÃO DIZ. O original em inglês foi calibrado contra 74 ganchos reais de
vídeos curtos (os 15 primeiros segundos de legenda automática, os 8 mais e os 8 menos vistos de
cinco canais): separa bem gancho ruim de propósito de gancho real, e separa quase nada os acertos de
um criador dos erros dele mesmo. As listas em português foram traduzidas, não calibradas. Nota baixa
é motivo pra olhar de novo, nunca nota alta é promessa.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json"), encoding="utf-8"))["hooks"]

FILLER = {
    # en
    "basically", "actually", "literally", "just", "really", "very", "so", "kind", "sort", "like",
    "guys", "hey", "welcome", "today", "video", "subscribe", "channel",
    # pt
    "basicamente", "literalmente", "realmente", "tipo", "né", "então", "aí", "gente", "galera",
    "pessoal", "olá", "oi", "fala", "bem-vindo", "bem-vindos", "bem-vinda", "hoje", "vídeo",
    "inscreva", "inscreve", "canal", "sabe", "assim", "meio", "tá", "beleza", "bom",
}
VAGUE = {
    # en
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "game", "changer", "secret",
    "powerful", "ultimate", "best", "revolutionary", "mind", "blowing", "unbelievable",
    # pt
    "incrível", "incríveis", "insano", "insana", "absurdo", "absurda", "surreal", "bizarro",
    "enorme", "gigante", "top", "melhor", "poderoso", "poderosa", "revolucionário",
    "revolucionária", "definitivo", "definitiva", "perfeito", "perfeita", "sensacional",
    "inacreditável", "brabo", "braba", "foda", "monstro", "absurdamente", "simplesmente",
}
CONCRETE = re.compile(
    r"\b(\d[\d,.]*\s?(%|k|m|x|s|h|mil|mi|bi)?|[$]\d|R\$\s?\d|"
    r"\d+\s?(second|minute|hour|day|week|month|year)s?|"
    r"\d+\s?(segundos?|minutos?|horas?|dias?|semanas?|m[eê]s|meses|anos?))\b", re.I)
YOU = re.compile(
    r"\b(you|your|you're|youre|yourself|"
    r"você|vocês|vc|vcs|seu|sua|seus|suas|te|ti|contigo|tu|teu|tua|teus|tuas)\b", re.I)
STAKE = re.compile(
    r"\b(lose|losing|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead|"
    r"perde|perder|perdendo|perdeu|desperdiç\w*|jogando fora|jogar fora|desist\w*|falh\w*|"
    r"erro|erros|errando|errar|quebrad\w*|falid\w*|custa|custo|custou|risco|antes|pare|"
    r"para de|parar de|nunca|morre|morrer|morrendo|mort[oa]|prejuízo|cair|caindo)\b", re.I)
CURIOSITY = re.compile(
    r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually|"
    r"por que|por quê|como|o que|qual|quais|até|mas|porém|só que|ninguém|quase|exceto|motivo|"
    r"razão|na verdade|segredo|ninguém te)\b", re.I)
# frase que já se responde não deixa pergunta aberta
CLOSED = re.compile(r"\b(because|so that|which means|porque|por isso|o que significa|ou seja)\b", re.I)

def words(t): return re.findall(r"[\w'%$.-]+", t.lower())

def specificity(t):
    w = words(t)
    if not w: return 0
    nums = len(CONCRETE.findall(t))
    vague = sum(1 for x in w if x in VAGUE)
    filler = sum(1 for x in w if x in FILLER)
    s = 34 + nums * 22 - vague * 16 - filler * 5
    # nome próprio fora do começo da frase conta como coisa com nome
    s += min(18, 6 * sum(1 for x in t.split()[1:] if x[:1].isupper()))
    return max(0, min(100, s))

def address(t):
    n = len(YOU.findall(t))
    first = 30 if YOU.search(" ".join(t.split()[:6])) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t):
    n = len(STAKE.findall(t))
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETE.search(t) else 0)))

def curiosity(t):
    n = len(CURIOSITY.findall(t))
    q = 18 if t.strip().endswith("?") else 0
    closed = -18 if CLOSED.search(t) else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t):
    n = len(words(t))
    if n == 0: return 0
    # 9 a 24 palavras é a faixa de um gancho falado em até 10 segundos, a ~150 palavras por minuto
    if 9 <= n <= 24: return 100
    if n < 9:  return max(30, 100 - (9 - n) * 11)
    return max(10, 100 - (n - 24) * 7)

PROPS = [("ESPECÍFICO", specificity), ("COM VOCÊ", address), ("EM JOGO", stakes),
         ("CURIOSIDADE", curiosity), ("CURTO", brevity)]

def classify(t):
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, t, re.I))
        if n > hits: best, hits = f, n
    return (best["name"] if best else "Sem fórmula"), hits

def score(t):
    parts = {n: fn(t) for n, fn in PROPS}
    vals = list(parts.values())
    verdict = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t)
    return parts, verdict, name, hits

def band(v): return "FORTE" if v >= 72 else "DÁ PRA USAR" if v >= 55 else "FRACO"

FIX = {
    "ESPECÍFICO": "troque um adjetivo por um número, um nome ou uma data",
    "COM VOCÊ": "diga 'você' nas seis primeiras palavras",
    "EM JOGO": "diga quanto custa pra pessoa continuar fazendo do jeito de hoje",
    "CURIOSIDADE": "corte a metade da frase que já responde a si mesma",
    "CURTO": "de 9 a 24 palavras. Leia em voz alta e pare onde o fôlego acaba",
}

def report(t, parts, verdict, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {k:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'VEREDITO':<12} {verdict:3d}  {band(verdict)}")
    print(f"    fórmula      {name}" + (f"  ({hits} padr{'ões' if hits != 1 else 'ão'})" if hits
          else "  (nenhuma fórmula bateu - em geral isso é resumo, não gancho)"))
    low = min(parts, key=parts.get)
    print(f"    mais fraca   {low} - {FIX[low]}")

def main():
    for s in (sys.stdout, sys.stderr):
        try: s.reconfigure(encoding="utf-8")
        except Exception: pass
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0], encoding="utf-8").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        parts, verdict, name, hits = score(t)
        out.append({"hook": t.strip(), "properties": parts, "verdict": verdict,
                    "band": band(verdict), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out], indent=1,
                         ensure_ascii=False)); return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  vencedor: {out[0]['hook'].strip()}  ({out[0]['verdict']}, {out[0]['band']})\n")

if __name__ == "__main__":
    main()
