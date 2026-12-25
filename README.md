# wt-filmes-engine
WT FILMES — Motor de renderização audiovisual

Episódios 3D verticais, com personagens fixos, renderizados no GitHub Actions.

## Como fazer um episódio
1. Copie `episodios/ep001.json` e edite as falas.
2. Envie para a branch `producao`. O workflow começa sozinho.
3. O resultado aparece na branch `resultados`: `previa/` (imagens), `episodio.mp4` e `log.txt`.

A branch `resultados` guarda só a última execução. Baixe o vídeo que quiser manter.

## Opções de uma fala
- `expressao`: neutro, feliz, triste, bravo, surpreso
- `gesto`: nenhum, acenar, apontar, explicar, pular, pensar
- `camera`: aberta, close

## Pastas
- `assets/personagens.json`: aparência e voz de cada personagem
- `engine/`: validação, vozes, render (Blender) e montagem (FFmpeg)

## Ferramentas
Blender, Kokoro (voz), Rhubarb Lip Sync (boca) e FFmpeg.
