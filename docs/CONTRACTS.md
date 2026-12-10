# Contratos — semântica consolidada, assinaturas pendentes R02
Decisões 010–021. Não constituem implementação ou ABI.
| Caso | Autoridade | Operações |
|---|---|---|
| Lifecycle | Core + storage | preparar criação, confirmar R, publicar, abrir referência, unlock, lock, close, troca |
| Workspace | Core + storage | listar/criar/renomear/selecionar, configuração modular |
| Segurança | Core + crypto/storage | perfil, alteração senha, recuperação de acesso, regeneração de R |
| Backup | Core + recovery/storage | agendar, criar, verificar, histórico, restaurar em novo destino |
| Settings | Core + adaptador | preferências globais e protegidas, privacidade |
## Identidade e resultados
Core emite OperationId; UI RequestId facultativo para correlação. VaultId, KeyGenerationId, WorkspaceId distintos; Epoch de sessão, revisão de estado e revisão de cabeçalho/banco não intercambiáveis. Mudanças concorrentemente disputáveis exigem revisão esperada. Eventos e respostas antigas não podem reintroduzir dados privados.
Estados sugeridos: NoVault, Opening, Locked, Unlocking, Unlocked, Locking, RecoveryRequired, Closing; operações com Prepare/AwaitingConfirmation/Committing/Verifying, resultado terminal Confirmed, Rejected, CancelledBeforeCommit, OutcomeUnknown. Nomes Rust ainda não homologados. Failed lock permanece protegido visualmente e bloqueia novas operações até confirmar limpeza/reconciliação. Cancelamento antes do commit não publica; após início de publicação aguardar confirmação/reconciliação sem prometer rollback. OutcomeUnknown impede retry cego; verificar destino e identidade autenticados, preservar origem e estado, solicitar credencial se necessário. Não prometer exactly-once após crash.
## Segredos
Senha e R entram por canal de propriedade exclusiva, não mensagem clonável/Debug, logs ou fila genérica. UI recebe R somente para cerimônia visual aprovada, confirmação mediante reentrada e declaração de guarda; expiração, cancelamento/revogação descartam buffers. R não é RK. O contrato exato de Iced e worker deve provar ausência de cópias evitáveis e exposição por UIA/IME/clipboard. Sem acesso a conteúdo depois da revogação; erros públicos sanitizados (credencial ou integridade não confirmada, bloqueio, operação ocupada, incompatibilidade, destino inválido, falha de I/O, espaço, recuperação necessária).
## Candidatos a fechar
Nome workspace: 1–64 escalares, limite de bytes explícito, NFC/casefold versionados, até 100 por cofre (propostas da Direção, limite R01 divergente era 80 escalares); Principal inicial; revisão esperada em writes. Detalhar invalidation, ownership, classes de erro, efeitos, estados e testes por operação. Tipos e parâmetros concretos não homologados.
