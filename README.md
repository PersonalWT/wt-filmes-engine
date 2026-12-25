# WT FILMES Engine

Motor independente de produção 3D do WT FILMES. O Base44 permanece como painel de gestão e fonte de verdade dos cadastros.

## Estado da entrega

Fundação técnica inicial: laboratório 3D em Three.js, cenário blockout do Vale do Sossego, personagem temporário para blocking, contratos de jobs e documentação de integração.

**Importante:** este protótipo ainda não produz episódios MP4. O modelo de Dona Alzira é apenas um blockout geométrico e não substitui sua referência individual ou ficha aprovada.

## Requisitos

- Node.js 20+
- npm

## Executar

```bash
npm install
npm run dev
```

Validar:

```bash
npm run typecheck
npm run build
```

## Estrutura

- `src/characters`: personagens.
- `src/scenes`: cenários reutilizáveis.
- `src/animation`: atuação e animação.
- `src/pipeline`: contratos de renderização.
- `docs`: arquitetura e integração Base44.

## Princípios

1. Não apagar nem recriar dados do Base44.
2. Não substituir referências visuais aprovadas sem autorização.
3. Não armazenar segredos no Git.
4. Não usar GitHub Actions como render farm gratuita ilimitada.
5. Validar Dona Alzira antes de escalar para o elenco e episódios.

Consulte `docs/ARCHITECTURE.md` e `docs/BASE44-INTEGRATION.md`.
