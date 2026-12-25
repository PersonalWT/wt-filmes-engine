#!/usr/bin/env bash
# Envia o conteúdo da pasta "publicar" para a branch "resultados" (sempre um único commit).
set -euo pipefail
cd publicar
rm -rf .git
git init -q -b resultados
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add -A
git commit -qm "Resultados de ${GITHUB_SHA::7} (execução ${GITHUB_RUN_NUMBER})"
git push -qf "https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}.git" resultados
