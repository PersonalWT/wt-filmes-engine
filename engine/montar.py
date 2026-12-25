"""Junta quadros, vozes e legendas em um MP4.

Uso: python engine/montar.py saida episodio.mp4
"""
import json
import subprocess
import sys
from pathlib import Path

saida = Path(sys.argv[1])
destino = Path(sys.argv[2]).resolve()
linha = json.loads((saida / "linha_do_tempo.json").read_text(encoding="utf-8"))
estilo = "Fontsize=11,Bold=1,Outline=2,MarginV=45,MarginL=20,MarginR=20"
subprocess.run(
    ["ffmpeg", "-y", "-framerate", str(linha["fps"]), "-i", "quadros/%05d.png",
     "-i", "audio.wav", "-vf", f"subtitles=legendas.srt:force_style='{estilo}'",
     "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "24",
     "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(destino)],
    cwd=saida, check=True)
print(f"Vídeo: {destino}")
