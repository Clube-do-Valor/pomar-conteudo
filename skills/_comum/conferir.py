# Confere um texto do POMAR antes de mostrar: tamanho pelo formato e os sinais de "cara de IA".
# É o mesmo conferidor para as três skills (cacar-ganchos, linkedin, tweet).
#
# Uso:
#   python conferir.py <arquivo.md> --formato tweet|threads|fio|linkedin|legenda|carrossel
#   python conferir.py --texto "o gancho" --formato linkedin --so-gancho
#   ... --voz transcricao.txt   (o que a pessoa fala assim na transcrição vira aviso, não erro)
#
# No arquivo, cada peça fica num bloco de código (``` ... ```); sem bloco, o arquivo inteiro é uma peça.
# No --formato fio, cada bloco é um tweet do fio, na ordem.
# Sai com código 1 se tiver algo para rever. Regra: rodar, corrigir e rodar de novo até zerar.
import argparse, re, sys

sys.stdout.reconfigure(encoding="utf-8")

# formato: (limite total, limite do gancho visível antes do "ver mais", nome)
LIMITES = {
    "tweet":     (280, 280, "tweet no X"),
    "threads":   (500, 500, "post no Threads"),
    "fio":       (280, 280, "fio no X"),
    "linkedin":  (3000, 140, "post de LinkedIn"),
    "legenda":   (2200, 125, "legenda do Instagram"),
    "carrossel": (2200, 125, "legenda do carrossel"),
}
FIO_MEIO = 250
URL = re.compile(r"https?://\S+")

# (nome, regex). Todos com IGNORECASE. São sinais: a pessoa decide, mas tem que justificar.
SINAIS = [
    ("travessão", r"[—–]"),
    ("contraste encenado (não é X, é Y)", r"\bnão (é|era|foi|são|tem|está)\b[^.!?\n]{1,60}?[,.;:]\s*(é|era|foi|são|tem|está)\b"),
    ("contraste encenado (não é sobre X)", r"\bnão é sobre\b"),
    ("contraste encenado (X, não Y.)", r",\s*não (o|a|os|as|um|uma|é)\b[^.!?\n,]{1,35}[.!]"),
    ("contraste encenado (Não X. Y.)", r"(^|[.!?]\s+)não [^.!?\n]{1,40}\.\s+(é|são|foi)\b"),
    ("pergunta que se responde sozinha", r"(^|[.!?\n]\s*)[^.!?\n]{1,30}\?\s+[^.!?\n?]{1,30}[.!]"),
    ("sem X, sem Y, sem Z", r"\bsem [^,.\n]{1,30},\s*sem\b"),
    ("trio forçado (X, Y e Z.)", r"(^|[.!?]\s+)\w+, \w+ e \w+[.!]"),
    ("abertura encenada", r"\b(a verdade é que|vamos lá|deixa eu te (contar|falar)|deixe-me (contar|explicar)|vou te contar uma coisa|presta atenção|spoiler:|plot twist|o segredo\?)"),
    ("\"leia de novo\"", r"\bleia (isso )?de novo\b|\brelei?a\b"),
    ("\"pensa nisso\"", r"\bpens[ae] nisso\b|\bfica a reflexão\b"),
    ("pedido de curtir/repostar", r"\b(curt[ae]|compartilh[ae]|repost[ae]|salv[ae] (esse|este) post|deixa (seu|teu) like|me segue|comenta aí)\b"),
    ("fecho de coach", r"faz sentido (pra|para) (você|ti)|\bconcorda\?|o que você acha\?"),
]


def ler(a):
    if a.texto is not None:
        return [a.texto]
    with open(a.arquivo, encoding="utf-8") as f:
        txt = f.read()
    blocos = re.findall(r"```[^\n]*\n(.*?)```", txt, flags=re.S)
    return [b.strip() for b in blocos] if blocos else [txt.strip()]


def conta(t):
    return len(URL.sub("x" * 23, t))  # no X, link conta 23


def primeiro_trecho(t):
    return t.split("\n\n")[0] if "\n\n" in t else t.split("\n")[0]


ap = argparse.ArgumentParser(description="Confere tamanho e sinais de IA de um texto do POMAR.")
ap.add_argument("arquivo", nargs="?")
ap.add_argument("--texto")
ap.add_argument("--formato", required=True, choices=sorted(LIMITES))
ap.add_argument("--so-gancho", action="store_true", help="confere só o gancho (o texto é a primeira frase)")
ap.add_argument("--voz", help="transcrição da pessoa: padrão que ela usa na fala vira aviso")
a = ap.parse_args()
if a.texto is None and not a.arquivo:
    ap.error("passe um arquivo ou --texto")

voz = ""
if a.voz:
    with open(a.voz, encoding="utf-8", errors="replace") as f:
        voz = f.read()

total, gancho, nome = LIMITES[a.formato]
pecas = ler(a)
rever = 0
print(f"Formato: {nome}" + (" (só o gancho)" if a.so_gancho else ""))
for k, t in enumerate(pecas, 1):
    n = conta(t)
    problemas, avisos = [], []
    if a.so_gancho:
        if n > gancho: problemas.append(f"gancho com {n} caracteres; o visível é ~{gancho}")
    elif a.formato == "fio":
        meio = 1 < k < len(pecas)
        lim = FIO_MEIO if meio else total
        if n > lim: problemas.append(f"passou de {lim} ({n})")
        if k == 1 and re.match(r"\s*(fio\b|thread\b|🧵|1\s*/)", t, re.I): problemas.append('o primeiro não abre com "Fio:" nem "1/N"')
        if k < len(pecas) and URL.search(t): problemas.append("link só numa resposta depois do fio")
    else:
        if n > total: problemas.append(f"passou de {total} ({n})")
        if a.formato in ("linkedin", "legenda", "carrossel"):
            g = conta(primeiro_trecho(t))
            if g > gancho: problemas.append(f"a abertura tem {g} caracteres antes da primeira quebra; o visível antes do \"ver mais\" é ~{gancho}")
            pars = [p for p in re.split(r"\n\s*\n", t) if p.strip()]
            uma = sum(1 for p in pars if len(re.findall(r"[.!?](\s|$)", p.strip())) <= 1 and "\n" not in p.strip())
            if len(pars) >= 8 and uma / len(pars) >= 0.8:
                problemas.append("uma frase por linha no post inteiro: junte frases em parágrafos de 2 a 3 linhas")
    for nome_s, rx in SINAIS:
        m = re.search(rx, t, re.I | re.M)
        if not m: continue
        if voz and nome_s != "travessão" and re.search(rx, voz, re.I | re.M):
            avisos.append(f"{nome_s} (você fala assim na transcrição: pode manter, sem repetir)")
        else:
            problemas.append(f'{nome_s}: "{m.group(0).strip()[:60]}"')
    rever += bool(problemas)
    print(f"{k:>2}. {n:>4} caracteres  " + ("OK" if not problemas else "REVER"))
    for p in problemas: print(f"      - {p}")
    for p in avisos: print(f"      ~ aviso: {p}")
print(f"\n{len(pecas)} peça(s), {rever} para rever." + (" Corrija e rode de novo." if rever else ""))
sys.exit(1 if rever else 0)
