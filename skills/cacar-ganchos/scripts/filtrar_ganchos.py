# Filtra, entre os ~950 ganchos validados, os que mais se parecem com a transcrição do tronco.
# É a MESMA lógica do filtrarGanchos() do Sistema POMAR (etapa A), para não haver duas versões do método:
#   1) palavras de 5+ letras da transcrição (minúsculas, com acento);
#   2) cada gancho ganha 1 ponto por palavra do "exemplo + molde" que aparece na transcrição;
#   3) entram os 90 de maior pontuação (empate: ordem da base);
#   4) e mais 6 de cada tipo, espalhados pela lista, para a base não ficar só num tipo de gancho.
# Saída (uma linha por gancho):  id|molde reusável|tipo|gancho original
#
# Uso:
#   python filtrar_ganchos.py transcricao.txt            (ou .md)
#   python filtrar_ganchos.py - < transcricao.txt        (lê da entrada padrão)
#   python filtrar_ganchos.py transcricao.txt --top 90 --por-tipo 6
import argparse, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "ganchos.json")
PAL = re.compile(r"[a-zà-ú]{5,}")

ap = argparse.ArgumentParser(description="Filtra os ganchos validados mais próximos de uma transcrição.")
ap.add_argument("transcricao", help="arquivo .txt/.md com a transcrição, ou - para ler da entrada padrão")
ap.add_argument("--top", type=int, default=90, help="quantos ganchos por semelhança (padrão 90, igual ao sistema)")
ap.add_argument("--por-tipo", type=int, default=6, help="quantos de cada tipo, espalhados (padrão 6, igual ao sistema)")
a = ap.parse_args()

if a.transcricao == "-":
    sys.stdin.reconfigure(encoding="utf-8")
    tr = sys.stdin.read()
else:
    with open(a.transcricao, encoding="utf-8", errors="replace") as f:
        tr = f.read()
if len(tr.strip()) < 300:
    raise SystemExit("A transcrição está curta demais (menos de 300 caracteres). Confira se colou o texto inteiro do vídeo.")

with open(BASE, encoding="utf-8") as f:
    G = json.load(f)  # [exemplo, molde, tipo, tema, plataforma, formato]

pal = set(PAL.findall(tr.lower()))
pont = []
for i, g in enumerate(G):
    w = PAL.findall((g[0] + " " + g[1]).lower())
    pont.append((sum(1 for x in w if x in pal), i))
pont.sort(key=lambda x: -x[0])  # sort estável: empate fica na ordem da base, como no sistema

escolhidos = list(dict.fromkeys(i for _, i in pont[: a.top]))
vistos = set(escolhidos)
por_tipo = {}
for i, g in enumerate(G):
    por_tipo.setdefault(g[2], []).append(i)
for lista in por_tipo.values():
    for k in range(min(a.por_tipo, len(lista))):
        i = lista[(k * len(lista)) // a.por_tipo]
        if i not in vistos:
            vistos.add(i); escolhidos.append(i)

print("id|molde reusável|tipo|gancho original")
for i in escolhidos:
    g = G[i]
    print(f"{i}|{g[1] or g[0]}|{g[2]}|{g[0]}")
