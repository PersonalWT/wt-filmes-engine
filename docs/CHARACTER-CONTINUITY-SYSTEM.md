# Sistema de continuidade de personagens — WT FILMES

## Regra central

Produzir e aprovar um personagem por vez. Um personagem só entra na biblioteca oficial de produção quando seu dossiê visual, modelo, rig, expressões, voz e testes forem identificados por versão e aprovados. Não iniciar o próximo personagem enquanto o atual não tiver um pacote mínimo consistente, salvo tarefas independentes de infraestrutura.

## Ordem de produção

1. Dona Alzira
2. Segunda
3. Milagrosa
4. Especialista
5. Competitivo
6. Wellington

A ordem segue a folha de referência enviada pelo criador. Se a ficha oficial do Base44 indicar outra informação, registrar a divergência e não sobrescrever silenciosamente.

## Passaporte obrigatório de cada personagem

Cada personagem terá um diretório próprio em `characters/<slug>/` e um dossiê com:

- Identidade: nome, idade indicada na referência, papel, personalidade e relações confirmadas.
- Aparência imutável: silhueta, proporções, rosto, cabelo, pele, figurino, calçados e acessórios.
- Paleta: cores aproximadas e materiais.
- Model sheet: frente, 3/4, perfil, costas e close facial.
- Expressões: neutra, alegria, tristeza, raiva, surpresa, medo, desconfiança e fala.
- Rig: hierarquia, pivôs, limites e convenções de nomes.
- Biblioteca de atuação: idle, andar, sentar, levantar, falar, apontar, acenar, reagir e ações específicas.
- Voz: timbre, faixa, ritmo, pronúncia, emoção e amostra aprovada.
- Continuidade narrativa: fatos confirmados, relações, objetos pessoais, hábitos e limites de caracterização.
- Arquivos: modelo fonte, export GLB, texturas, áudio, previews e hash/versão.
- Aprovações: status, data, versão e responsável.

## Estados de produção

`unstarted → reference_review → design_locked → modeling → rigging → expression_tests → animation_tests → voice_tests → approved → production_ready`

Um estado não pode avançar sem evidência. `approved` exige aprovação explícita do criador. Revisões criam nova versão; não apagam a anterior.

## Controle de continuidade por episódio

Cada cena registra:
- IDs e versões dos personagens utilizados.
- Figurino e acessórios usados naquele episódio.
- Estado emocional no início e no fim.
- Posição, orientação e ação.
- Props tocados ou carregados.
- Fala, intenção e visema/segmento de lip sync.
- Estado de continuidade recebido da cena anterior.

## Regra de bloqueio

Não alterar design, voz, idade aparente, personalidade, relações, figurino-base ou fatos biográficos sem registrar motivo e obter aprovação. Roupa alternativa e ferimentos temporários devem ser variações identificadas, não substituições do modelo-base.

## Política de assets

Referências individuais aprovadas são fonte de identidade. A folha coletiva é referência de elenco e estilo. A imagem de vídeo viral é referência de linguagem de modelagem/animação, não referência para copiar personagens, cenas, roupas ou identidade de terceiros.

## Qualidade mínima antes de produção

- Identidade reconhecível em frente, 3/4 e perfil.
- Silhueta legível em miniatura.
- Deformações de rig sem colapso evidente.
- Expressões legíveis em enquadramento vertical.
- Teste de fala com boca sincronizada.
- Teste de interação com pelo menos um prop.
- Export GLB reimportado e validado.
- Versão e aprovação registradas.
