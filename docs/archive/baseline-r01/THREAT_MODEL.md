# Modelo de ameaças — rascunho

Ativos: conteúdo dos cofres, senhas, chaves, backups, metadados sensíveis, integridade e disponibilidade. Fronteiras: disco, memória do processo, interface, SO e mídia externa.

| Ameaça | Mitigação a validar | Limite |
|---|---|---|
| Cópia de cofre bloqueado | Criptografia e KDF adequada | Senhas fracas continuam vulneráveis |
| Alteração externa | Autenticação/integridade e falha segura | Não impede exclusão ou substituição por backup antigo válido |
| Corrupção/interrupção | Transações, backups e restauração testada | Falha física pode destruir cópias no mesmo disco |
| Vazamento por arquivos auxiliares | Configuração e testes de persistência | Metadados externos podem revelar existência/tamanho |
| Cofre desbloqueado/malware | Bloqueio, redução de exposição em memória | Não há garantia contra SO comprometido |
| Credencial de recuperação exposta | Guarda separada, política de rotação | Credenciais antigas podem abrir backups antigos |

Definir explicitamente proteção contra rollback, concorrência, reparse points/caminhos Windows, ataques offline e limites de recuperação. Não presumir que a integridade criptográfica detecta toda substituição por versão válida anterior.
