# Edita o tronco cru para o YouTube a partir de transcricao.json + cortes.json.
# Uso: python editar.py <video_cru> <pasta_do_projeto> [--amostra SEGUNDOS] [--ritmo 1.0]
#   A pasta do projeto tem transcricao.json e cortes.json (formato em references/cortes.md).
# Para cada parte de cortes.json sai:
#   <nome>.mp4              o vídeo pronto (1080p, H.264, som em -14 LUFS)
#   <nome>-youtube.txt      título, descrição e capítulos com o tempo do vídeo editado
#   <nome>-mapa.json        o que foi mantido (para conferir)
# O que o script faz:
#   - tira os trechos marcados em "remover" (erros, repetições, conversa fora do vídeo)
#   - encurta os silêncios: pausa acima de PAUSA_MAX vira uma pausa curta e natural
#   - alterna um zoom leve (punch-in) a cada plano, para o corte não pular na cara
#   - trata a cor (um pouco mais de contraste e pele mais quente) e o som (ruído, compressão, volume)
#   - põe o título do capítulo na tela por alguns segundos quando o assunto muda
import sys, os, json, subprocess, argparse, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE = os.path.join(AQUI, "..", "assets", "fonts", "Inter.ttf")

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("pasta")
ap.add_argument("--amostra", type=float, default=0, help="renderiza só os primeiros N segundos de cada parte, para conferir")
ap.add_argument("--ritmo", type=float, default=None, help="acelera mantendo o tom (1.0 = normal; 1.1 = 10%% mais rápido)")
a = ap.parse_args()
PASTA = os.path.abspath(a.pasta)
cfg = json.load(open(os.path.join(PASTA, "cortes.json"), encoding="utf-8"))
words = [w for s in json.load(open(os.path.join(PASTA, "transcricao.json"), encoding="utf-8")) for w in s["words"]]
FPS = 30
PAUSA_MAX = cfg.get("pausa_max", 0.6)     # pausa maior que isso é encurtada
RESPIRO = cfg.get("respiro", 0.22)         # quanto de pausa fica entre uma frase e outra
ZOOM = cfg.get("zoom", 1.12)               # 1.0 desliga o punch-in
RITMO = a.ritmo or cfg.get("ritmo", 1.0)
CAP_SEG = 4.0                              # quanto tempo o título do capítulo fica na tela

_v = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.split()
try: NOVO = int(_v[2].split(".")[0].lstrip("n")) >= 7   # ffmpeg 7+ lê o filtro de arquivo com -/filter_complex
except Exception: NOVO = True

def run(args):
    r = subprocess.run(args, cwd=PASTA, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: sys.exit("ERRO do ffmpeg:\n" + r.stderr[-3000:])
    return r.stdout

def snap(t): return round(t * FPS) / FPS
def hms(t):
    t = int(round(t)); return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"

info = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                       "stream=width,height:stream_side_data=rotation:format=duration", "-of", "json", os.path.abspath(a.video)]))
st = info["streams"][0]; W, H = st["width"], st["height"]
rot = abs(int(float((st.get("side_data_list") or [{}])[0].get("rotation", 0) or 0)))
if rot in (90, 270): W, H = H, W
DUR = float(info["format"]["duration"])
# saída sempre 1920x1080 (ou 1080x1920 se o vídeo for em pé)
OW, OH = (1920, 1080) if W >= H else (1080, 1920)
if W < H: print("AVISO: o vídeo está em pé. O YouTube mostra com faixas pretas dos lados. O ideal é gravar deitado.")

remover = [(float(r[0]), float(r[1])) for r in cfg.get("remover", [])]
def removido(t0, t1): return any(t0 < e and t1 > s for s, e in remover)

def planos(ini, fim):
    """Trechos mantidos (tempo do vídeo cru), quebrando nas pausas longas e nos cortes."""
    ws = [w for w in words if w["s"] >= ini and w["e"] <= fim and not removido(w["s"], w["e"])]
    if not ws: return []
    segs, start, prev = [], max(ini, ws[0]["s"] - 0.15), ws[0]
    for w in ws[1:]:
        gap = w["s"] - prev["e"]
        if gap >= PAUSA_MAX or removido(prev["e"], w["s"]):
            segs.append([start, prev["e"] + RESPIRO / 2])
            start = w["s"] - RESPIRO / 2
        prev = w
    segs.append([start, min(fim, prev["e"] + 0.5)])
    out = []
    for s, e in segs:
        s, e = snap(max(0, s)), snap(min(DUR, e))
        if e - s < 0.25: continue
        if out and s <= out[-1][1]: out[-1][1] = e
        else: out.append([s, e])
    return out

def mapear(t, segs):
    """Tempo no vídeo cru -> tempo no vídeo editado."""
    acc = 0.0
    for s, e in segs:
        if t < s: return acc / RITMO
        if t <= e: return (acc + t - s) / RITMO
        acc += e - s
    return acc / RITMO

def fonte(tam, peso="Bold"):
    f = ImageFont.truetype(FONTE, tam)
    try: f.set_variation_by_name(peso)
    except Exception: pass
    return f

def png_capitulo(txt, n, caminho):
    """Título do capítulo no canto de baixo: tarja escura com o número e o título."""
    esc = OW / 1920
    f1, f2 = fonte(int(26 * esc), "SemiBold"), fonte(int(44 * esc), "Bold")
    rot_txt = f"PARTE {n}" if n else "COMEÇA AQUI"
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w = int(max(d.textlength(txt, font=f2), d.textlength(rot_txt, font=f1)) + 72 * esc)
    h = int(132 * esc)
    im = Image.new("RGBA", (w + int(12 * esc), h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, w + int(12 * esc), h], radius=int(18 * esc), fill=(22, 23, 26, 228))
    dr.rounded_rectangle([0, 0, int(10 * esc), h], radius=int(4 * esc), fill=(226, 184, 103, 255))
    dr.text((int(40 * esc), int(24 * esc)), rot_txt, font=f1, fill=(200, 201, 206, 255))
    dr.text((int(40 * esc), int(58 * esc)), txt, font=f2, fill=(255, 255, 255, 255))
    im.save(caminho)
    return im.size

def soma(rs): return "+".join(f"between(t,{s:.3f},{e:.3f})" for s, e in rs) or "0"

partes = cfg.get("partes") or [{"nome": "tronco-editado", "inicio": 0, "fim": None}]
for p in partes:
    nome = p.get("nome", "tronco-editado")
    ini, fim = float(p.get("inicio") or 0), float(p.get("fim") or DUR)
    segs = planos(ini, fim)
    if not segs: print(f"{nome}: nada a manter"); continue
    if a.amostra:
        acc, corte = 0, []
        for s, e in segs:
            if acc >= a.amostra * RITMO: break
            e2 = min(e, s + a.amostra * RITMO - acc); corte.append([s, e2]); acc += e2 - s
        segs = corte
    total = sum(e - s for s, e in segs)
    bruto = fim - ini
    print(f"{nome}: {len(segs)} planos · {hms(bruto)} cru -> {hms(total / RITMO)} editado")

    # planos no tempo do vídeo editado (antes do ritmo), para o zoom alternado
    outr, acc = [], 0.0
    for s, e in segs: outr.append((acc, acc + e - s)); acc += e - s
    zoom_rs = [r for i, r in enumerate(outr) if i % 2 == 1 and r[1] - r[0] > 1.2] if ZOOM > 1.001 else []

    caps = [c for c in cfg.get("capitulos", []) if ini <= float(c["t"]) <= fim and (p.get("nome") == c.get("parte", p.get("nome")))]
    caps_out = sorted(((mapear(float(c["t"]), segs), c["titulo"]) for c in caps), key=lambda x: x[0])

    # filtro: entra só o que foi mantido, com som e imagem juntos
    sel = soma(segs)
    GRADE = ("eq=contrast=1.06:brightness=-0.01:saturation=1.06:gamma=0.98,"
             "colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.03")
    fc = [f"[0:v]fps={FPS},select='{sel}',setpts=N/{FPS}/TB,scale={OW}:{OH}:force_original_aspect_ratio=decrease,"
          f"pad={OW}:{OH}:(ow-iw)/2:(oh-ih)/2,setsar=1,{GRADE}[base]"]
    # áudio das emendas: cada plano ganha fade de 12 ms nas bordas, para o corte não estalar
    SR = 48000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.abspath(a.video), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    au = np.frombuffer(raw, np.float32); del raw
    F = int(0.012 * SR); rampa = np.linspace(0, 1, F, dtype=np.float32)
    pedacos = []
    for s0, e0 in segs:
        x = au[int(round(s0 * SR)):int(round(e0 * SR))].copy()
        if len(x) > 2 * F: x[:F] *= rampa; x[-F:] *= rampa[::-1]
        pedacos.append(x)
    del au
    out_a = np.clip(np.concatenate(pedacos), -1, 1); del pedacos
    wav = os.path.join(PASTA, f"_{nome}-audio.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out_a * 32767).astype(np.int16).tobytes())
    del out_a
    fc.append(f"[1:a]highpass=f=70,afftdn=nf=-25,"
              f"acompressor=threshold=-20dB:ratio=3:attack=5:release=150,"
              + (f"atempo={RITMO}," if abs(RITMO - 1) > 0.001 else "") +
              "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]")
    ult = "base"
    if zoom_rs:
        zw, zh = int(OW * ZOOM) // 2 * 2, int(OH * ZOOM) // 2 * 2
        fc.append(f"[base]split[b1][b2];[b2]scale={zw}:{zh},crop={OW}:{OH}:(iw-{OW})/2:(ih-{OH})/2.6[z];"
                  f"[b1][z]overlay=enable='{soma(zoom_rs)}'[vz]")
        ult = "vz"
    if abs(RITMO - 1) > 0.001:
        fc.append(f"[{ult}]setpts=PTS/{RITMO},fps={FPS}[vr]"); ult = "vr"
    entradas = []
    for k, (t, titulo) in enumerate(caps_out):
        if t > total / RITMO - 2: continue
        png = os.path.join(PASTA, f"_cap{k}.png"); png_capitulo(titulo, k if caps_out[0][0] < 1 else k + 1, png)
        entradas += ["-i", png]; idx = len(entradas) // 2 + 1
        x, y = int(70 * OW / 1920), int(OH - 132 * OW / 1920 - 70 * OW / 1920)
        t0, t1 = max(t, 0.4), max(t, 0.4) + CAP_SEG
        fc.append(f"[{idx}:v]format=rgba,fade=t=in:st={t0:.2f}:d=0.3:alpha=1,fade=t=out:st={t1 - 0.3:.2f}:d=0.3:alpha=1[c{k}];"
                  f"[{ult}][c{k}]overlay={x}:{y}:enable='between(t,{t0:.2f},{t1:.2f})'[o{k}]")
        ult = f"o{k}"
    fc.append(f"[{ult}]format=yuv420p[v]")
    script = os.path.join(PASTA, f"_{nome}.filtro")
    open(script, "w", encoding="utf-8").write(";\n".join(fc))
    saida = os.path.join(PASTA, f"{nome}{'-amostra' if a.amostra else ''}.mp4")
    args = ["ffmpeg", "-y", "-v", "error", "-stats", "-stats_period", "30", "-i", os.path.abspath(a.video)]
    args += ["-i", wav]
    for i in range(0, len(entradas), 2): args += ["-loop", "1", "-i", entradas[i + 1]]
    args += (["-/filter_complex", script] if NOVO else ["-filter_complex_script", script]) + ["-map", "[v]", "-map", "[a]", "-shortest",
             "-c:v", "libx264", "-preset", "veryfast" if a.amostra else "faster", "-crf", "20",
             "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", saida]
    print("Renderizando... (o ffmpeg mostra o tempo já feito)", flush=True)
    r = subprocess.run(args, cwd=PASTA)
    if r.returncode: sys.exit("ERRO no render. Veja a mensagem acima.")
    for f in os.listdir(PASTA):
        if (f.startswith("_cap") and f.endswith(".png")) or f == f"_{nome}-audio.wav": os.remove(os.path.join(PASTA, f))

    # textos do YouTube com os capítulos no tempo do vídeo editado
    yt = [p.get("titulo", ""), "", p.get("descricao", "").strip(), ""]
    if caps_out:
        lista = list(caps_out)
        if lista[0][0] > 0.5: lista.insert(0, (0, p.get("abertura", "Abertura")))
        else: lista[0] = (0, lista[0][1])
        fim_v = total / RITMO; ok = []
        for k2, (t2, tt) in enumerate(lista):   # YouTube: cada capítulo com 10 s ou mais
            prox = lista[k2 + 1][0] if k2 + 1 < len(lista) else fim_v
            if k2 > 0 and prox - t2 < 10: print(f"AVISO: o capítulo '{tt}' teria menos de 10 s e foi juntado ao anterior (regra do YouTube)."); continue
            ok.append((t2, tt))
        lista = ok
        yt += ["Capítulos:"] + [f"{hms(t)} {tt}" for t, tt in lista] + [""]
        if len(lista) < 3: yt.append("(O YouTube só mostra capítulos com 3 ou mais. Com menos, eles aparecem só como texto.)")
    if p.get("cta"): yt += ["", p["cta"]]
    open(os.path.join(PASTA, f"{nome}-youtube.txt"), "w", encoding="utf-8").write("\n".join(yt).strip() + "\n")
    m = subprocess.run(["ffmpeg", "-v", "info", "-nostats", "-i", saida, "-map", "0:a", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    lufs = [l.strip() for l in m.splitlines() if l.strip().startswith("I:")]
    if lufs: print("    Volume medido:", lufs[-1], "(meta: -14 LUFS)")
    if len(p.get("titulo", "")) > 100: print("AVISO: título com", len(p.get("titulo", "")), "caracteres; o YouTube aceita até 100 (aparecem uns 70).")
    json.dump({"ritmo": RITMO, "planos": segs, "capitulos": caps_out}, open(os.path.join(PASTA, f"{nome}-mapa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"OK: {saida}\n    {os.path.join(PASTA, nome + '-youtube.txt')}")
