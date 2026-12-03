# Confere os tweets de um arquivo antes de entregar: tamanho (até 280), travessão e fecho proibido.
# Uso: python conferir_tweets.py tweets-<tema>.md
# No arquivo, cada tweet fica num bloco de código (``` ... ```). Fora dos blocos é comentário e não conta.
# A contagem é por caractere, como o X conta texto em português. Link conta como 23 no X; emoji pode contar 2.
import re, sys

sys.stdout.reconfigure(encoding="utf-8")
if len(sys.argv) != 2:
    raise SystemExit("Uso: python conferir_tweets.py <arquivo .md>")
with open(sys.argv[1], encoding="utf-8") as f:
    txt = f.read()

blocos = re.findall(r"```[^\n]*\n(.*?)```", txt, flags=re.S)
if not blocos:
    raise SystemExit("Nenhum tweet encontrado: cada tweet tem que estar num bloco de código (``` ... ```).")

URL = re.compile(r"https?://\S+")
PROIBIDO = ["faz sentido pra você", "faz sentido pra ti", "faz sentido para você", "concorda?"]
problemas = 0
for k, b in enumerate(blocos, 1):
    t = b.strip()
    n = len(URL.sub("x" * 23, t))
    avisos = []
    if n > 280: avisos.append(f"passou de 280 ({n})")
    if "—" in t or "–" in t: avisos.append("tem travessão")
    if any(p in t.lower() for p in PROIBIDO): avisos.append("fecho proibido")
    problemas += bool(avisos)
    print(f"{k:>2}. {n:>3} caracteres  {'OK' if not avisos else 'REVER: ' + '; '.join(avisos)}")
print(f"\n{len(blocos)} tweets, {problemas} para rever.")
sys.exit(1 if problemas else 0)
