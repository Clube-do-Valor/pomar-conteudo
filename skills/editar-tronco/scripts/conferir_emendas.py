# Confere as emendas do vídeo editado: transcreve uns segundos em volta de cada corte de "remover"
# e mostra o que ficou dito, para ver se a frase emenda direito. Também mostra o começo e o fim.
# Uso: python conferir_emendas.py <pasta_do_projeto> [nome=tronco-editado]
import sys, os, json, subprocess
import numpy as np
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding="utf-8")
PASTA = os.path.abspath(sys.argv[1])
NOME = sys.argv[2] if len(sys.argv) > 2 else "tronco-editado"
VID = os.path.join(PASTA, NOME + ".mp4")
mapa = json.load(open(os.path.join(PASTA, NOME + "-mapa.json"), encoding="utf-8"))
cortes = json.load(open(os.path.join(PASTA, "cortes.json"), encoding="utf-8"))
segs, ritmo = mapa["planos"], mapa.get("ritmo", 1.0)

def mapear(t):
    acc = 0.0
    for s, e in segs:
        if t < s: return acc / ritmo
        if t <= e: return (acc + t - s) / ritmo
        acc += e - s
    return acc / ritmo

def mmss(t): t = int(t); return f"{t // 60}:{t % 60:02d}"
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VID],
                           capture_output=True, text=True).stdout.strip() or 0)
pontos = [("começo", 0.0)] + [(f"corte {i + 1} ({r[2] if len(r) > 2 else 'sem motivo'})", mapear(float(r[1])))
                               for i, r in enumerate(cortes.get("remover", []))] + [("fim", max(0.0, dur - 4))]
m = WhisperModel("base", device="cpu", compute_type="int8")
for rot, t in pontos:
    ini = max(0.0, t - 2.5)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ini:.2f}", "-t", "5", "-i", VID, "-vn", "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    txt = " ".join(s.text.strip() for s in m.transcribe(np.frombuffer(raw, np.float32), language="pt")[0])
    print(f"[{mmss(t)}] {rot}: ...{txt}...")
print(f"\n{len(pontos) - 2} emendas de corte conferidas, mais o começo e o fim. Leia cada uma: a frase emenda sem palavra cortada pela metade?")
