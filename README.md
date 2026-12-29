# WT FILMES — Motor de renderização audiovisual

Motor de produção de episódios 3D verticais. A branch `producao` mantém o pipeline legado (Kokoro/Rhubarb) e o pipeline novo de elenco fitness (Blender + Edge-TTS + FFmpeg).

## Pipeline fitness (novo)

- `assets/elenco_fitness.json`: cadastro visual inicial dos seis personagens.
- `src/gerar_personagens.py`: gera um arquivo Blender independente por personagem em `caracteres/*.blend`.
- `src/render_episodio.py`: lê JSON do episódio, gera falas Edge-TTS, importa modelos, anima ações simples, renderiza quadros em Workbench/CPU e monta MP4 com FFmpeg.
- `episodios/ep002.json`: exemplo de episódio do novo elenco.
- `saida/`: arquivos temporários e MP4 final (não versionados).

## Como executar no GitHub Actions

1. Faça push de um episódio `episodios/epNNN.json` na branch `producao`, ou execute manualmente o workflow **WT FILMES — Render CPU**.
2. O workflow instala Blender, Edge-TTS e FFmpeg no runner Ubuntu a cada execução (ambiente efêmero, sem instalação no computador do usuário). Uma etapa de validação confirma `ffmpeg`, `ffprobe`, encoder H.264 (`libx264`), AAC e filtro `scale` antes da renderização.
3. Gera os seis `.blend` se ainda não existirem no workspace.
4. Renderiza o MP4 e disponibiliza MP4 + modelos como Artifact por 14 dias.
5. Opcionalmente cria GitHub Release quando marcado no disparo manual.
6. Se configurados, notifica o Base44 por webhook.

### Configuração do webhook Base44

- GitHub Secret: `WT_ENGINE_SECRET`
- GitHub Actions Variable: `BASE44_WEBHOOK_URL`

O endpoint deve aceitar `POST` com `Authorization: Bearer <WT_ENGINE_SECRET>` e JSON com evento, status, episódio, caminho do vídeo e URL da execução. O valor secreto nunca é armazenado no repositório. O webhook recebe o caminho/URL da execução; não recebe o binário do vídeo.

## JSON do episódio

Ver `episodios/ep002.json`. IDs permitidos: `alzira`, `segunda`, `milagrosa`, `especialista`, `competitivo`, `wellington`. Cada fala informa `quem`, `texto`, e opcionalmente `acao`/ `gesto`, `expressao`, `camera` e `voz`.

Ações animadas inicialmente: falar, andar, treinar/agachar, acenar e apontar. Cenário fitness inicial: academia.

## Pipeline legado

Os arquivos `engine/`, `assets/personagens.json` e `episodios/ep001.json` foram preservados. O fluxo anterior baseado em Kokoro/Rhubarb continua separado e não é substituído pelo novo elenco fitness.

## Limites reais

- Edge-TTS é um serviço online: exige internet e disponibilidade do serviço; não é síntese offline.
- GitHub-hosted runners não oferecem GPU garantida. Workbench é escolhido para renderização CPU leve, com qualidade visual mais simples que Eevee/Cycles.
- O tempo de render depende da duração, resolução e quantidade de quadros; limites e cotas do GitHub Actions continuam aplicáveis.
- Os modelos gerados são blocky estilizados com rig básico. São assets iniciais de produção, não personagens de animação cinematográfica final com rig facial avançado.
