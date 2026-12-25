# Contrato de integração Base44

Este documento descreve o contrato-alvo. Nenhum endpoint foi conectado ainda. Os campos reais devem ser conferidos na exportação do app Base44 antes de codificar a integração.

## Fonte de verdade

Base44 continua dono dos cadastros de personagens, cenários, roteiros, cenas, episódios e aprovações. O motor não recria nem apaga esses registros.

## Segurança

- Segredos apenas no servidor/secret manager.
- Nunca expor `WT_ENGINE_SECRET` no navegador, repositório ou logs.
- Validar autenticação, schema, IDs e permissões.
- Webhooks com assinatura HMAC, timestamp e proteção contra replay.
- Atualizações de status idempotentes.

## Exemplo conceitual de solicitação

```json
{
  "episodeId": "episode-id",
  "sceneIds": ["scene-id"],
  "characterIds": ["dona-alzira"],
  "profile": { "width": 1080, "height": 1920, "fps": 24, "format": "mp4" }
}
```

Exemplo ilustrativo, não endpoint real.

## Resposta conceitual

```json
{ "jobId": "job-id", "status": "queued", "progress": 0 }
```
