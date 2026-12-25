# Arquitetura do WT FILMES

## Componentes

- **Base44:** painel, autenticação, cadastros, aprovações e acompanhamento.
- **Engine:** composição 3D, cenas, personagens e preparação da atuação.
- **Render worker:** execução isolada de renderização e codificação.
- **Storage privado:** referências, assets aprovados e vídeos finais.

## Fluxo de produção planejado

1. Roteiro e cenas aprovados no Base44.
2. Base44 solicita job autenticado.
3. Engine valida IDs e permissões.
4. Worker prepara cenário, personagens, áudio e animações.
5. Renderizador produz quadros.
6. FFmpeg codifica áudio e vídeo em MP4.
7. Resultado é enviado ao storage privado.
8. Engine comunica status, progresso e arquivo ao Base44.

## Tecnologias candidatas

- Three.js + TypeScript para laboratório e cenas 3D.
- Blender para modelagem/rigging/render offline se os testes mostrarem vantagem.
- Piper para voz local pt-BR, após avaliar qualidade e licença do modelo de voz.
- Rhubarb Lip Sync como candidato para sincronização labial.
- FFmpeg para codificação MP4.
- GitHub Actions para CI e automações curtas, não como render farm gratuita ilimitada.

## Limites da primeira fundação

- Não gera MP4 ainda.
- Dona Alzira é um blockout temporário, não o modelo oficial.
- Sem fila persistente, worker, webhook ou upload integrado.
- Renderização headless precisa ser testada no hardware-alvo.

## Marcos

1. Build e preview visual.
2. Modelo final da Dona Alzira usando referências aprovadas.
3. Rig e biblioteca de ações.
4. Voz pt-BR e lip sync.
5. Prova de render MP4 curta.
6. Integração autenticada Base44.
7. Elenco completo e episódios.
