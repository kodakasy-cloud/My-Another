# Arquitetura — direção consolidada
Decisões 001, 009, 014, 019, 021, 022. Um processo, um binário my-another.exe; crates não são fronteira de isolamento de memória.
| Crate/caminho | Dono | Responsabilidade |
|---|---|---|
| app / my-another | 01 | Composition root, integração Windows e shutdown |
| crates/core / ma-core | 01 | Domínio, portas, coordenador, tipos e erros |
| crates/crypto / ma-crypto | 02 | Primitivas de bibliotecas, envelopes, segredos |
| crates/storage / ma-storage | 02 | Banco, transações, schema, leases, formato físico |
| crates/recovery / ma-recovery | 02 | Backup, verificação, restore, recuperação |
| crates/gui / ma-gui | 03 | Iced, estados, mensagens, Adaptive e UX |
A → B: A depende de B. app → core/gui/storage/recovery (crypto apenas se composição exigir; sem chaves brutas); gui → core; storage → core/crypto; recovery → core/storage/crypto; core e crypto sem dependências internas. Sem ciclos. Portas definidas no core, adaptadores injetados. Nenhuma aresta foi adicionada ao Cargo nesta revisão.
## Execução
Coordenador admite comandos, controla epoch, prioridade do lock e resultados. Worker dedicado único possui contexto sensível, conexão e operações de recuperação; operações custosas nunca no loop de UI. Revogação e retirada da interface protegida ocorrem sem esperar fila de I/O. Finalização efetiva exige fechamento/limpeza, não mero esconder UI.
Propostas a validar: uma instância por usuário Windows, um cofre aberto por instância; lease exclusivo até Close, inclusive Locked sem segredos; fila limitada (candidato 8 comandos não sensíveis), credenciais sem fila genérica, cancelamento cooperativo, mas nunca interromper commit arbitrariamente. Timeout de drenagem candidato 5s, sem representar conclusão falsa. Testar concorrência entre processos/usuários, identidade por handle, alias/reparse e lock de SO.
## Workspaces
Workspace é entidade interna; seleção e nomes protegidos. Criar Principal junto com o cofre (candidato), listar, criar, renomear, selecionar, habilitar/desabilitar módulos disponíveis sem apagar conteúdo; módulos de produtividade não implementados. Sem exclusão/nesting na Foundation como proposta de redução de risco. IDs opacos tipados, UUID aleatório candidato; revisão de limites e normalização no contrato R02. Registry de módulos somente planejamento. 
## Fronteiras
GUI não consulta SQL ou arquivos sensíveis, nem recebe chaves internas. Core não depende de Iced ou SQLCipher. Controle de revogação não depende de worker livre. Preferências globais sem conteúdo protegido; internas no banco cifrado.
