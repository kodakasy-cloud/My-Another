# Contratos entre departamentos — proposta

01 define contratos de domínio e casos de uso em colaboração com 02 e 03. Não fixar assinaturas Rust antes da revisão conjunta.

| Contrato | Operações a especificar | Produtor / consumidor |
|---|---|---|
| Vault lifecycle | criar, abrir, desbloquear, bloquear, fechar | 01 / 02 e 03 |
| Workspace | criar, listar, renomear, selecionar; exclusão a definir | 01 / 02 e 03 |
| Persistence | transações, schema, erros, concorrência, migração | 01 e 02 / app |
| Recovery | backup, verificar, restaurar, recuperar acesso | 01 e 02 / 03 |
| Settings | tema, preferências e segurança; separar globais e internas | 01 / 02 e 03 |

Estados conceituais: sem cofre aberto, desbloqueando, desbloqueado, bloqueando, bloqueado, falha recuperável. Definir comportamento quando uma gravação está em curso e quando o bloqueio falha.

Erros públicos devem ser tipados e sanitizados. Nunca incluir senha, chave, conteúdo de registro ou caminhos sensíveis em diagnóstico público. GUI recebe estados e resultados, não chaves de dados. Senhas fornecidas para desbloqueio devem ter vida útil minimizada; especificar tratamento de buffers e cópias.

Mudança de contrato: proposta com ID de tarefa, motivo, tipos/semântica, compatibilidade, consumidores afetados, testes e aprovação da Direção. Nenhuma assinatura é considerada homologada neste documento.
