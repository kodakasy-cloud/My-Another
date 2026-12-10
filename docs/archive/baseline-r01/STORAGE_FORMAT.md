# Formato de armazenamento — especificação pendente

Aprovado: banco criptografado independente por cofre, contendo espaços de trabalho. Extensão `.myanother` e SQLite/SQLCipher são candidatos.

02 deve propor: estrutura física e metadados visíveis; identificação e versão; chave de dados e credenciais de acesso; atomicidade da criação/alteração de credenciais; schema e migrações; estratégia de locking; tratamento de WAL/journal/temporários; validação de abertura; limites de tamanho e erros; portabilidade entre computadores Windows; compatibilidade de backups.

Não copiar banco ativo como se fosse arquivo estático sem estratégia consistente validada. Não introduzir persistência em texto puro para contornar integração. Não fixar tabelas de notas/agenda/finanças na Foundation sem necessidade justificada.
