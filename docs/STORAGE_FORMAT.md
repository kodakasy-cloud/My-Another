# Armazenamento — layout e publicação
Decisões 004, 011–013, 018, 021. Estrutura normativa de diretório; nomes e formato binário abaixo candidatos a especificação R02.
```text
<identificador-neutro>.myanother/
  vault.meta
  vault.db
  vault.lock
  vault.db-journal   (transitório do motor)
  .pending/          (artefatos autorizados, cifrados)
<identificador>.myanother-backup  (arquivo portátil candidato)
```
Sem gerenciador de gerações de banco, swaps in-place, open do DB isolado ou WAL inicial (DELETE journal + synchronous FULL, temp_store MEMORY candidatos; validar codec/HMAC/temporários). Cofre ativo NTFS local candidato; mídia de backup condicionada a homologação. Staging exclusivo irmão no mesmo volume do destino final. Nenhum overwrite; bloquear corrida com destino existente, reparse, alias e links; usar handles e lease real, marcador não é lock. 
Header V1 versionado e autenticado com VaultId/KeyGenerationId, KDF, salt, nonce, envelopes P/R, revisão, parâmetros necessários; nomes de usuário/conteúdo ficam dentro do DB. Valores externos não confiáveis até validação. Especificar encoding canônico, limites, AAD, MAC e validação cruzada de identidade/header/banco. 
Criar: preparar banco/header cifrados e verificar; confirmar R; fechar/flush e publicar sem sobrescrever; reabrir/verificar destino, só então sucesso Locked. Antes do commit cancelável, depois reconciliar autenticadamente sem destruir origem. Rewrap: candidato de header no mesmo volume, verificar/flush/substituir com protocolo Windows testado, validar selecionado; cópia temporária anterior somente recuperação explícita e curta retenção. Não prometer atomicidade universal ou descarte físico.
Migrações: versão explícita, backup prévio verificado, transação quando suportada e pós-checagem; recusar versões superiores/não suportadas; migração não transacional e codec fora da fase. Gate de versão/formato, matriz de crash e I/O, protocolos de lease e limites de tamanho devem ser entregues pelo 02. Nenhum DB foi criado nesta revisão.
