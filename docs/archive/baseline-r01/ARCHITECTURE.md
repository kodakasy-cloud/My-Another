# Arquitetura — baseline conceitual

Monólito modular em Cargo Workspace. Um executável Windows integra bibliotecas internas. Não há fronteira de segurança em tempo de execução apenas por separar crates.

| Caminho | Responsável | Função |
|---|---|---|
| app/ | 01 | Composição, inicialização e ciclo de vida |
| crates/core/ | 01 | Domínio, casos de uso, portas e erros públicos |
| crates/crypto/ | 02 | Operações criptográficas e tratamento de chaves |
| crates/storage/ | 02 | Banco criptografado, transações e migrações |
| crates/recovery/ | 02 | Backups, verificação, restauração e recuperação |
| crates/gui/ | 03 | Iced, estados de tela, temas e acessibilidade |
| assets/ | 03 | Recursos visuais com licenças verificadas |
| docs/ | Compartilhado | Direção coordena decisões e contratos |

## Direção de dependências proposta (A → B: A depende de B)
```
app → core, gui, storage, recovery (crypto se necessário para composição)
gui → core
storage → core, crypto
recovery → core, storage, crypto
core → nenhuma implementação concreta interna
crypto → nenhuma camada de interface ou domínio
```
As arestas representam permissões propostas, não dependências já adicionadas aos manifests. Evitar ciclos. Core define interfaces; adaptadores implementam; app injeta implementações. GUI não acessa diretamente SQL, arquivos de cofres ou chaves de dados. Core não importa Iced, SQLCipher ou adaptadores concretos.

Operações custosas de I/O e derivação de chaves não devem bloquear a interface. Estratégia de execução e cancelamento ainda será definida. Não expor chaves em DTOs, logs ou mensagens de interface.
