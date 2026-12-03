# Transcreve o tronco no próprio computador (faster-whisper), com o tempo de cada palavra.
# O áudio não sai da máquina.
# Uso: python transcrever.py <video> [pasta_saida] [modelo=base] [--refazer]
# Saídas na pasta: transcricao.json (palavra por palavra) e transcricao.txt (texto com marcas de tempo).
# - "base" (padrão) é rápido e dá conta do corte. "small" erra menos palavras e leva umas 3 vezes mais.
# - Com "base", um vídeo de 25 minutos leva de 6 a 15 minutos, conforme o computador.
import sys, os, json, subprocess, time
import numpy as np
from faster_whisper import WhisperModel

sys.stdout.reconfigure(encoding="utf-8")
src = sys.argv[1]
out = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else os.path.dirname(os.path.abspath(src)))
args = [x for x in sys.argv[1:] if not x.startswith("--")]
modelo = args[2] if len(args) > 2 else "base"
os.makedirs(out, exist_ok=True)

def hms(t):
    t = int(t); return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"

if os.path.exists(os.path.join(out, "transcricao.json")) and "--refazer" not in sys.argv:
    print("Já existe transcricao.json nesta pasta: usando a que está pronta. Para transcrever de novo, rode com --refazer.")
    sys.exit(0)
t0 = time.time()
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                     capture_output=True).stdout
audio = np.frombuffer(raw, np.float32)
dur = len(audio) / 16000
print(f"Áudio: {hms(dur)}. Transcrevendo com o modelo {modelo}...", flush=True)
m = WhisperModel(modelo, device="cpu", compute_type="int8", cpu_threads=max(2, (os.cpu_count() or 4) - 1))
segs, _ = m.transcribe(audio, language="pt", word_timestamps=True, vad_filter=True,
                       vad_parameters={"min_silence_duration_ms": 400})
res, linhas = [], []
for s in segs:
    res.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                "words": [{"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2)} for w in (s.words or [])]})
    linhas.append(f"[{hms(s.start)}] {s.text.strip()}")
    print(f"  {hms(s.start)} / {hms(dur)}", end="\r", flush=True)
json.dump(res, open(os.path.join(out, "transcricao.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(out, "transcricao.txt"), "w", encoding="utf-8").write("\n".join(linhas) + "\n")
print(f"\nOK: {len(res)} trechos em {time.time() - t0:.0f}s -> {out}")
