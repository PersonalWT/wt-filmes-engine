"""Confere um episódio antes de gastar tempo de render."""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXPRESSOES = {"neutro", "feliz", "triste", "bravo", "surpreso"}
GESTOS = {"nenhum", "acenar", "apontar", "explicar", "pular", "pensar"}
CAMERAS = {"aberta", "close"}
CENARIOS = {"sala"}


def validar(ep, personagens):
    erros = []
    if ep.get("cenario") not in CENARIOS:
        erros.append(f"cenário desconhecido: {ep.get('cenario')}")
    for campo in ("fps", "largura", "altura"):
        if not isinstance(ep.get(campo), int) or ep[campo] <= 0:
            erros.append(f"{campo} deve ser um número inteiro positivo")
    elenco = {p.get("id") for p in ep.get("personagens", [])}
    for pid in elenco:
        if pid not in personagens:
            erros.append(f"personagem não cadastrado: {pid}")
    if not ep.get("falas"):
        erros.append("o episódio não tem falas")
    for i, fala in enumerate(ep.get("falas", []), 1):
        if fala.get("quem") not in elenco:
            erros.append(f"fala {i}: '{fala.get('quem')}' não está no elenco")
        if not fala.get("texto", "").strip():
            erros.append(f"fala {i}: texto vazio")
        for campo, opcoes, padrao in (("expressao", EXPRESSOES, "neutro"),
                                      ("gesto", GESTOS, "nenhum"),
                                      ("camera", CAMERAS, "aberta")):
            if fala.get(campo, padrao) not in opcoes:
                erros.append(f"fala {i}: {campo} inválido: {fala[campo]}")
    return erros


def carregar(caminho):
    ep = json.loads(Path(caminho).read_text(encoding="utf-8"))
    personagens = json.loads((RAIZ / "assets/personagens.json").read_text(encoding="utf-8"))
    erros = validar(ep, personagens)
    if erros:
        raise SystemExit("Episódio inválido:\n- " + "\n- ".join(erros))
    return ep, personagens


if __name__ == "__main__":
    carregar(sys.argv[1])
    print("Episódio válido.")
