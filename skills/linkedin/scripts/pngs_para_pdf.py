# Junta os slides do carrossel (01.png, 02.png...) num PDF para postar no LinkedIn como documento.
# Uso: python pngs_para_pdf.py <pasta dos slides> <saida.pdf>
# Pega só os .png, em ordem de nome (a folha.jpg do carrossel-tweet fica de fora).
import os, sys

sys.stdout.reconfigure(encoding="utf-8")
try:
    from PIL import Image
except ImportError:
    raise SystemExit("Falta o Pillow. Rode: pip install pillow")

if len(sys.argv) != 3:
    raise SystemExit("Uso: python pngs_para_pdf.py <pasta dos slides> <saida.pdf>")
pasta, saida = sys.argv[1], sys.argv[2]
nomes = sorted(n for n in os.listdir(pasta) if n.lower().endswith(".png"))
if not nomes:
    raise SystemExit(f"Nenhum .png em {pasta}. Confira a pasta slides/ do carrossel.")

imgs = [Image.open(os.path.join(pasta, n)).convert("RGB") for n in nomes]
imgs[0].save(saida, "PDF", save_all=True, append_images=imgs[1:], resolution=150)
print(f"PDF com {len(imgs)} páginas: {saida}")
print("Ordem: " + ", ".join(nomes))
