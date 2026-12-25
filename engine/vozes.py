"""Gera as vozes (Kokoro), o movimento da boca (Rhubarb), a linha do tempo e as legendas.

Uso: python engine/vozes.py episodios/ep001.json saida [--simular]
--simular troca as vozes por silêncio, para testar sem Kokoro nem Rhubarb.
"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

from validar import carregar

TAXA = 24000
PAUSA = 0.35


def salvar_wav(caminho, audio):
    with wave.open(str(caminho), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(TAXA)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())


def tempo_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def main():
    ep, personagens = carregar(sys.argv[1])
    saida = Path(sys.argv[2])
    saida.mkdir(parents=True, exist_ok=True)
    simular = "--simular" in sys.argv
    pipeline = None
    if not simular:
        from kokoro import KPipeline
        pipeline = KPipeline(lang_code="p", repo_id="hexgrad/Kokoro-82M")

    pausa = np.zeros(int(PAUSA * TAXA), dtype=np.float32)
    trilha, falas, legendas = [pausa], [], []
    t = PAUSA
    for i, fala in enumerate(ep["falas"]):
        p = personagens[fala["quem"]]
        if simular:
            audio = np.zeros(TAXA * 2, dtype=np.float32)
        else:
            partes = [np.asarray(a, dtype=np.float32) for _, _, a in
                      pipeline(fala["texto"], voice=p["voz"], speed=p["velocidade"])]
            audio = np.concatenate(partes)
        wav = saida / f"fala_{i:02}.wav"
        salvar_wav(wav, audio)

        boca = []
        if not simular:
            roteiro = saida / f"fala_{i:02}.txt"
            roteiro.write_text(fala["texto"], encoding="utf-8")
            destino = saida / f"boca_{i:02}.json"
            subprocess.run(["rhubarb", "-r", "phonetic", "-f", "json", "-d", str(roteiro),
                            "-o", str(destino), str(wav)], check=True)
            boca = json.loads(destino.read_text())["mouthCues"]

        dur = len(audio) / TAXA
        falas.append({**fala, "inicio": t, "fim": t + dur, "boca": boca})
        legendas.append(f"{i + 1}\n{tempo_srt(t)} --> {tempo_srt(t + dur)}\n"
                        f"{p['nome']}: {fala['texto']}\n")
        trilha += [audio, pausa]
        t += dur + PAUSA

    total = np.concatenate(trilha)
    salvar_wav(saida / "audio.wav", total)
    (saida / "legendas.srt").write_text("\n".join(legendas), encoding="utf-8")
    linha = {**ep, "falas": falas, "duracao": len(total) / TAXA}
    (saida / "linha_do_tempo.json").write_text(
        json.dumps(linha, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Duração: {linha['duracao']:.1f} s")


if __name__ == "__main__":
    main()
