# Plano de produção — WT FILMES

## Fase 0 — Fundação técnica (iniciada)
- [x] Criar repositório e aplicação Three.js inicial.
- [x] Criar blockout provisório de Dona Alzira.
- [x] Criar blockout de Vale do Sossego.
- [x] Definir contrato inicial de job.
- [x] Criar CI de typecheck/build.
- [ ] Executar CI real e corrigir falhas observadas.
- [ ] Testar o protótipo em navegador e dispositivo de desempenho modesto.

## Fase 1 — Primeiro personagem aprovado
- Localizar no Base44 a referência individual e ficha de Dona Alzira.
- Extrair proporções, cabelo, rosto, roupa, cores e acessórios.
- Criar modelo final estilizado mantendo a identidade aprovada.
- Preparar rig simples: raiz, tronco, cabeça, braços, antebraços, pernas e pés.
- Criar biblioteca inicial: idle, falar, apontar, acenar, surpresa e reação.
- Validar poses de frente, 3/4 e perfil.

## Fase 2 — Voz e atuação
- Comparar opções locais gratuitas de TTS em português brasileiro.
- Testar naturalidade, pronúncia, emoção, velocidade e consistência.
- Definir pipeline de limpeza e normalização de áudio.
- Testar alinhamento de fonemas/visemas e sincronização labial.
- Produzir diálogo de 10–20 segundos para avaliação.

## Fase 3 — Cena piloto
- Construir cenário Vale do Sossego com elementos reutilizáveis.
- Criar storyboard, lista de planos e continuidade.
- Produzir animatic antes de render final.
- Ajustar câmera, iluminação, atuação e ritmo.
- Gerar sequência de quadros e codificar MP4.
- Avaliar qualidade, tempo de render e tamanho do arquivo.

## Fase 4 — Integração operacional
- Conferir o schema real do Base44.
- Implementar autenticação servidor-servidor.
- Criar fila persistente, tentativas, cancelamento e logs.
- Implementar retorno idempotente de progresso e conclusão.
- Guardar vídeos em storage privado e registrar referência no episódio.

## Fase 5 — Escala
- Repetir pipeline para os outros cinco personagens.
- Construir biblioteca de cenários e props.
- Criar templates de episódio, câmera, atuação e som.
- Automatizar validações e prévias.
- Só então avaliar maior automação de episódios completos.

## Regra de avanço

Não declarar uma fase concluída sem evidência verificável: build, teste, imagem/preview, arquivo renderizado ou integração testada. Não usar GitHub Actions como render farm ilimitada. O custo zero é uma meta de projeto, não uma garantia de capacidade ou qualidade ilimitada.
