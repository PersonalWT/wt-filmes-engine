# WT EXPLICA — pipeline Roblox 3D articulado

Este diretório inicia um fluxo separado para o avatar fixo WT EXPLICA. O pipeline legado em `src/` e o elenco anterior permanecem preservados.

## Direção aprovada
- Avatar Roblox/blocky 3D, não fotorrealista.
- Cabelo castanho-escuro ondulado, sobrancelhas marcadas e expressão amigável.
- Polo preta com marca WT verde, calça escura e tênis; relógio esportivo.
- Voz neural em português brasileiro.
- Vídeo vertical 1080x1920, alvo 30 fps.
- Cenas com ações próprias: falar/apontar, demonstrar exercício, reação, explicar anatomia e CTA.

## Arquitetura desejada
1. **Avatar e rig:** Blender; malha/peças blocky com armature reutilizável, controles faciais simples e shape keys ou troca de boca.
2. **Voz:** Edge-TTS como primeira opção, com voz neural pt-BR configurável; gerar áudio por fala e medir duração.
3. **Lip sync:** Rhubarb Lip Sync ou análise de fonemas/visemas; mapear para controles de boca do rig.
4. **Animação:** ações reutilizáveis (idle, talk, point, explain, squat, wave), câmera com keyframes e cortes por cena.
5. **Cenas educativas:** props e modelos anatômicos separados do avatar; sem deformações anatômicas enganosas.
6. **Montagem:** FFmpeg para concatenação, trilha, SFX, mixagem, legendas SRT e exportação H.264/AAC.
7. **Entrega:** MP4 + SRT + JSON do episódio + logs como GitHub Actions artifacts.

## Regras de qualidade
- Não usar stills com zoom como substituto de animação corporal.
- Não trocar o design do avatar entre cenas.
- A fala deve ser inteligível, com pausas naturais e sem velocidade excessiva.
- SFX não podem encobrir a narração.
- Verificar duração, resolução, fps, áudio e existência de movimento antes de marcar como concluído.
- Runner CPU pode produzir prévias, mas qualidade/cadência e tempo serão limitados; não prometer render cinematográfico em CPU.
- Cada render deve ser validado com FFprobe e, quando possível, inspeção visual de quadros.

## Estado
Documento de arquitetura inicial. O avatar final, rig facial, lip sync e animações ainda precisam ser implementados e validados. Não considerar este diretório um renderizador funcional completo.


## Motor executável v0.1
Arquivos adicionados:
- `create_avatar.py`: gera cena 3D vertical e animação blocky por keyframes.
- `.github/workflows/wt-explica.yml`: workflow isolado para renderizar, sintetizar voz, codificar MP4 e publicar artifact.

O workflow foi criado na branch `producao`. A existência do arquivo não prova que a renderização já passou; a validação depende de uma execução real no GitHub Actions.
