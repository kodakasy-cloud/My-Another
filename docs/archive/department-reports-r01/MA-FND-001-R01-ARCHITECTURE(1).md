# My Another — MA-FND-001-R01 — Core & Architecture

| Campo | Valor |
|---|---|
| Projeto | My Another — Created by Koda |
| Departamento | 01 — Core & Architecture |
| Ordem | MA-FND-001 |
| Revisão | R01 |
| Data | 09/12/2026 |
| Versão atual | V0.0.1 — Conception |
| Alvo | V0.1.0 — Foundation |
| Estado | especificação entregue — aguardando revisão |
| Autoridade de aprovação | Koda, por meio de 00 — General Direction |
| Natureza | Proposta técnica; nenhum contrato ou parâmetro novo homologado |

## 1. Resumo executivo

Recomenda-se conservar o monólito modular existente, com um único executável Windows, cinco bibliotecas internas e composição no executável. O core possuirá regras de domínio, portas abstratas e um coordenador de sessão; adaptadores do departamento 02 deterão recursos criptográficos, de armazenamento e recuperação. A GUI (03) consumirá apenas comandos, resultados e estados sanitizados. Um único cofre poderá estar aberto por processo; troca de cofre encerrará e invalidará a sessão anterior antes de autenticar a seguinte. Gravações serão transacionais, confirmadas somente após confirmação do adaptador, com falha de resultado incerto encaminhada à recuperação. A interface não receberá chaves de dados.

A arquitetura é uma proposta para revisão conjunta MA-FND-004, não uma autorização para MA-FND-005 a 010. Não foi criado código, modificado manifesto, instalada dependência, executado build ou publicado software.

### 1.1 Base documental efetivamente consultada

- Ordem de serviço anexada, `MA-FND-001-PROMPT(1).md`, datada de 09/12/2026.
- Pacote `My-Another-MA-FND-001-003-R01.zip`, raiz `My-Another-V0.0.1/`; SHA-256 do ZIP: `718fb21ee639ee100c988d0243f89cbab4f01198f393920c038c8ae98741a05b`. É o pacote mais recente localizado para esta fase, não uma entrega funcional.
- Foram lidos README.md, AGENTS.md, manifests raiz e membros e os documentos ARCHITECTURE, CONTRACTS, DECISIONS, DESIGN_SYSTEM, PRODUCT, RECOVERY, ROADMAP, SECURITY, STORAGE_FORMAT, TASKS, THREAT_MODEL e VALIDATION em docs/, além das ordens 02 e 03 em docs/prompts/. O pacote anterior V0.0.1 também foi localizado; o pacote atualizado prevalece.
- O manifesto atual já lista os seis membros e usa edição 2024/resolver 3; nenhum membro declara dependências. As arestas abaixo ainda não existem no Cargo.
- As ordens 02/03 foram lidas como requisitos de coordenação, não como seus resultados. Nenhum parecer desses departamentos é presumido.

### 1.2 Escopo e rastreabilidade das decisões existentes

| Decisão preservada | Implicação nesta especificação |
|---|---|
| MA-DEC-001 — C | Cofres independentes; workspaces são organização interna, não fronteira criptográfica. |
| MA-DEC-002 — A | Apenas Windows; portabilidade interna não significa suporte a outras plataformas. |
| MA-DEC-003 — A | Senha por cofre, sem senha global obrigatória. |
| MA-DEC-004 — B | Banco criptografado independente por cofre; mecanismo/formato a decidir com 02. |
| MA-DEC-005 — C | Backup manual/automático, histórico, verificação, restauração, chave individual e recuperação de acesso offline. |
| MA-DEC-006 — A | Open Source, licença específica pendente. |
| MA-DEC-007 — D | Adaptive: claro, escuro, sistema Windows, destaque personalizado. |
| MA-DEC-008 — A | Foundation: ciclo de vida do cofre, workspaces, configurações e recuperação; exclui notas, agenda, finanças e dashboard de produtividade funcionais. |
| MA-DEC-009 — B | Monólito modular, Cargo Workspace, composição estática. |

Premissas: computador de usuário final sem necessidade de Rust, conta online ou internet; dados sintéticos durante desenvolvimento; armazenamento primário em volume local; versões e sistemas de arquivos a homologar. Nada de servidor, telemetria, sincronização ou plugins externos. A divisão em crates separa responsabilidades, não isola memória contra um processo comprometido. O usuário pode apagar ou substituir arquivos fora do aplicativo; impedir isso não é objetivo da Foundation. A revisão das políticas de senha, retenção, bloqueio, recuperação e metadados é obrigatória. As nomenclaturas MA-A01 a MA-A12 são identificadores de propostas locais desta revisão, não novos MA-DEC.

## 2. Arquitetura e fronteiras

### 2.1 Grafo Cargo proposto

A → B significa que A depende de B. Dependências diretas máximas permitidas na Foundation:

| Membro / nome atual | Dependências internas diretas | Responsável | Responsabilidade |
|---|---|---|---|
| app/ — my-another | ma-core, ma-gui, ma-storage, ma-recovery; ma-crypto somente se necessário à composição | 01 | Executável, composição, execução, SO, encerramento e rotas de eventos |
| crates/core — ma-core | nenhuma | 01 | Entidades, validação, casos de uso, portas, estados, erros públicos |
| crates/crypto — ma-crypto | nenhuma | 02 | Primitivas consolidadas, derivação, credenciais, recursos sensíveis |
| crates/storage — ma-storage | ma-core, ma-crypto | 02 | Adaptador de persistência, sessão, transações, formato e locking |
| crates/recovery — ma-recovery | ma-core, ma-storage, ma-crypto | 02 | Adaptador de backups, verificação, restauração, recuperação |
| crates/gui — ma-gui | ma-core | 03 | Apresentação Iced, acessibilidade, mensagens, estado visual |

```mermaid
flowchart TD
    A["app"] --> G["ma-gui"]
    A --> R["ma-recovery"]
    A --> S["ma-storage"]
    A --> C["ma-core"]
    G --> C
    R --> S
    R --> C
    R --> X["ma-crypto"]
    S --> C
    S --> X
    A -. "se necessário" .-> X
```

Ordem topológica de construção (dependências primeiro): core e crypto; storage e gui; recovery; app. Sem ciclos. Proibidas: core → Iced/SQL/crypto concreto, GUI → storage/recovery/crypto concretos, storage → recovery, crypto → core. A integração usa portas do core; quando recovery precisa de snapshot consistente ou sessão exclusiva, recebe capacidade restrita fornecida por storage, nunca abre o mesmo banco em paralelo sem coordenação. App não manipula chave em bytes, apenas configura adaptadores. Reavaliar qualquer nova aresta sob revisão 00/01/02/03.

### 2.2 Organização lógica (nomes de módulos propostos; nenhum arquivo criado)

| Camada de ma-core | Conteúdo | Restrições |
|---|---|---|
| domain | VaultId, WorkspaceId, Vault, Workspace, Settings, invariantes e erros de domínio | Sem arquivos, relógio real, UI, SQL, KDF ou dependências de SO |
| application | Casos de uso de cofre, workspace, preferências, backup e recuperação; coordenador de sessão | Usa portas; não conhece formatos físicos |
| ports | VaultRepository/VaultSession, RecoveryPort, GlobalSettingsPort, Clock, IdSource, eventos de ciclo de vida | Sem tipos de biblioteca concreta; contratos semânticos §5 |
| public | Comandos, resultados, DTOs sanitizados, estados e erros | API consumida pela GUI; sem handles de banco ou chaves; exposição interna precisa ser restrita |

app: composition (construção de adaptadores, sem regras duplicadas), runtime (fila limitada e worker), platform (events Windows, caminhos e política de instância), bootstrap (preferências globais e seleção inicial), shutdown (drenagem e confirmação de fechamento). GlobalSettingsPort pode ser implementada por app (arquivo sem segredos) ou storage após acordo 02, sem vincular core ao formato.

Alternativas: crate application separado melhora independência em projetos grandes, mas cria superfície de coordenação precoce; concentrar tudo em app/GUI reduz arquivos, porém mistura regras e dificulta testes e segurança. Recomenda-se manter domínio e aplicação como módulos de ma-core e reavaliar separação se complexidade justificar. Preferir injeção de portas por composição (objeto/implementação genérica conforme revisão técnica), não singletons globais. Interfaces finais em Rust serão definidas na fase autorizada.

### 2.3 Composição e concorrência

1. Executável obtém guard de instância, carrega preferências públicas validadas, cria adaptadores e coordenador. Se preferências estiverem indisponíveis, indica modo de configuração não persistida; nunca inicializa cofre vazio em substituição silenciosa a dados existentes.
2. GUI envia comando para fachada da aplicação; filas e trabalho pesado são despachados para executor da aplicação. Core recebe eventos de sistema pela porta, não importa Win32.
3. Um ator/coordenador é proprietário exclusivo do ciclo de vida e serializa mutações por cofre. Snapshot/backup também passa pelo coordenador. Preferências globais possuem fila independente serializada.
4. Worker de I/O/KDF executa tarefas bloqueantes fora da thread Iced; capacidade inicial proposta: uma operação sensível ativa por sessão, até oito comandos não secretos pendentes, uma operação de backup/verificação por vez. Rejeitar excesso com Busy; não enfileirar múltiplas senhas. Lock/Close/Shutdown/Suspend têm sinal prioritário fora da fila comum.
5. O adaptador (02) cria e destrói handle de sessão opaco no worker proprietário. Não exigir Send/Sync sem comprovar compatibilidade do driver; preferir afinidade de thread. Core retém identificador/capacidade revogável, jamais chave bruta. Não transportar conexão ou segredos em eventos.
6. GUI trabalha com snapshots imutáveis e resultados correlacionados. Revogar a sessão e invalidar gerações antes de liberar outra. Nenhuma tarefa de cofre anterior poderá modificar cofre novo.
7. Runtime/execução assíncrona específica a decidir após proposta 03 (usar recursos Iced de integração e worker dedicado ou runtime consolidado; evitar dois runtimes e dependências desnecessárias). Sem thread por comando ou espera de I/O na UI.

## 3. Toolchain, política de build e distribuição

### 3.1 Proposta MA-A01 — plataforma e versões

| Item | Recomendação provisória | Justificativa / condição |
|---|---|---|
| Nomes | conservar my-another e ma-core/crypto/storage/recovery/gui | Já constam nos manifests; prefixo ma evita confusão com crate padrão core. Nome de binário my-another.exe. |
| Edição/resolver | Rust 2024, resolver 3 explícito | Já constam da raiz; Rust 1.85 estabilizou edição 2024 [R1,R2]. |
| Toolchain de build | Rust/Cargo 1.100.1 (stable pontual publicado em 27/11/2026 [R3]), x86_64-pc-windows-msvc | Candidato atual documentado; não instalado. Alternativa 1.98.1 se ambiente de Koda já o tiver e auditoria de segurança/compatibilidade o permitir. Fixar versão e componentes após revisão, sem depender do alias flutuante stable. |
| MSRV | 1.88.0 como piso inicial *a verificar*, não promessa de suporte | Manifesto de Iced 0.14.0 declara Rust 1.88 [R4]. O piso real pode subir conforme dependências, features e target; validar toda a árvore, incluindo nativos, e registrar rust-version efetivo. Alternativa: igualar MSRV à toolchain de release inicialmente, reduzindo matriz. |
| GUI | Iced 0.14.0, candidato de versão | Permite partir de versão publicada; 03 precisa validar features, renderer, eventos Windows e APIs. Não fixa paleta/design. |
| Windows homologação | Windows 11 x64 em versão ainda suportada pela Microsoft e identificada na matriz; desenvolvimento com MSVC/Windows SDK | Target MSVC é oficialmente suportado pelo Rust [R5]. Windows 10/ARM64/x86 excluídos da primeira homologação proposta, não declarados incompatíveis; decidir com 00. |
| Licença do produto | Apache-2.0 (proposta anterior, reforçada no §8) | Licença exata não aprovada. Não publicar enquanto pendente. |

Rust 2021/resolver 2 é alternativa se houver dependência bloqueante: requer justificativa e aprovação, pois o esqueleto já está em 2024. Resolver 3 considera declarações de rust-version no processo de resolução, mas não garante que todos os selecionados sejam compiláveis [R2]. Não usar ignore-rust-version para esconder incompatibilidade. Confirmar toolchain realmente disponível no PC e registrar versões exatas do Visual Studio Build Tools, SDK, runtime MSVC e componentes Rust (rustfmt, clippy). Versões de SDK e bibliotecas nativas pendentes de 02/03; não inferidas.

### 3.2 Repetibilidade e distribuição offline — proposta MA-A02

- Após autorização, versionar Cargo.lock (aplicativo), rust-toolchain.toml e configurações necessárias. Centralizar versões e recursos compartilhados no workspace; reduzir features default quando justificável. Sem dependências de branches git flutuantes; nenhuma atualização implícita de release.
- Primeiro ambiente controlado pode resolver e baixar dependências aprovadas; processo de release deve construir usando fontes cacheadas ou vendorizadas. Cargo vendor [R6] cobre fontes Cargo; não cobre SDK, linker, bibliotecas nativas, toolchain, fontes e outros assets. Inventariá-los com versão, origem, checksum e licença; evitar scripts que baixem artefatos durante build.
- Em ambiente Windows limpo executar, após aprovação, os gates abaixo (comandos de reprodução futuros, NÃO executados nesta tarefa):
  - `rustc -Vv`, `cargo -V`, `rustup show`; registrar OS/build, SDK, compilador C e target.
  - `cargo metadata --locked --offline --format-version 1` e `cargo tree --locked --offline --target x86_64-pc-windows-msvc`.
  - `cargo fmt --all -- --check`.
  - `cargo check --workspace --all-targets --locked --offline`.
  - `cargo clippy --workspace --all-targets --locked --offline -- -D warnings`.
  - `cargo test --workspace --locked --offline`.
  - `cargo build --release --locked --offline --target x86_64-pc-windows-msvc`.
- Executar matriz de MSRV com dependências compatíveis fixadas e mesma feature-set de release. Cargo.lock exato + toolchain + target + SDK + flags + ambiente tornam a resolução reproduzível; não prometer binários bit a bit até construir em dois ambientes limpos, comparar SHA-256 e entender discrepâncias (paths, debug, timestamps, assinatura). Registrar artefato final, checksum e SBOM.
- Release inicial recomendada: ZIP portátil contendo executável, dependências de runtime necessárias, assets e avisos de licença, sem código de instalador. Alternativa instalador offline assinado, mais conveniente porém agrega manutenção. Decidir política de assinatura, SmartScreen, runtime VC e renderer/DLL com 02/03. Não contornar políticas do Windows; executar sem privilégios administrativos quando possível. Testar conta padrão e rede desabilitada, sem toolchain no ambiente final.
- Preferências globais por usuário Windows em diretório de dados do aplicativo (candidato LocalAppData), não no diretório do executável por padrão; usuário escolhe cofre e destino de backup. Modo portátil com preferências junto ao executável é alternativa futura; carece revisão de privacidade, permissões e concorrência. Nunca guardar segredo em arquivo de configuração global.
- Build offline e uso offline são garantias distintas; a Foundation exige funcionamento offline integral mesmo para criar, restaurar e recuperar acesso. Testar pacote completo sem rede, sem download de fonte, driver, runtime ou ativo na primeira abertura.

## 4. Domínio e invariantes

### 4.1 Modelo conceitual — proposta MA-A03

| Tipo | Campos internos mínimos (sem fixar schema/assinatura) | Regras |
|---|---|---|
| Vault | VaultId, nome, created_at, revision, versão lógica de schema | ID estável; nome interno sensível; um banco criptografado; cada cofre tem credenciais independentes |
| Workspace | WorkspaceId, VaultId (vínculo lógico), nome, created_at, updated_at, revision | Pertence a exatamente um cofre; não move dados entre cofres; unicidade do nome dentro do cofre; sem credencial própria |
| GlobalSettings | versão, theme_mode, accent, locale, preferências gerais de janela; catálogo opcional de locais | Não contém senhas, chaves, workspace, rótulo interno ou conteúdo. Dados globais podem estar visíveis no disco. |
| VaultSettings | VaultId, revision, workspace selecionado, política de auto-bloqueio, configuração interna de backup | Persistidas dentro do cofre (ou mecanismo autenticado equivalente acordado com 02); nenhuma preferência interna acessível bloqueado |
| VaultLocator | identidade de arquivo/handle de abertura, caminho sob guarda do adaptador | Não é VaultId; caminho pode mudar; GUI somente recebe o estritamente necessário para seleção local |
| SessionRef | identificador de sessão efêmero e geração monotônica no processo | Nunca persistido, não é segredo criptográfico; inválido após bloqueio/fechamento |
| BackupRef | ID opaco de backup e vínculo autenticado ao cofre | Não é chave, caminho ou prova de autenticidade sem verificação do adaptador |

Identificadores: recomendar UUID v4 aleatório de 128 bits (candidato de representação, biblioteca/versão pendentes); geração por fonte segura delegada a IdSource/adaptador, nunca senha, nome ou caminho. IDs distintos por tipo no core. Rejeitar zero/nulo e conflitos confirmados por constraints, nova tentativa limitada apenas para criação. Restaurar preserva identidade lógica quando substituição de cofre original; nova cópia independente recebe novo VaultId e IDs internos podem ser preservados apenas com escopo no novo VaultId, após 02 comprovar reautenticação de metadados, isolamento e política de credenciais. Não copiar ou renomear arquivo e assumir novo cofre. Cópia independente não precisa entrar na Foundation; restauração em novo local como mesma linhagem pode existir, mas nunca abrir duas cópias como se fossem um único cofre ativo.

Timestamps UTC em precisão a definir (candidato milissegundos de Unix), sem uso para gerar IDs; tempo monotônico para inatividade, sem confiar em relógio civil para segurança. Revisões de entidade ou agregados incrementam em commit; checked increment, rejeitar overflow; evitar last-write-wins silencioso. A revisão inicial pode ser 0; a versão do schema é independente da versão do aplicativo.

### 4.2 Validação e regras de negócio propostas

- Nome de cofre/workspace: trim de espaço Unicode, NFC, 1–80 caracteres Unicode escalares após normalização e até 320 bytes UTF-8, rejeitar controles, quebras de linha, bidi override/isolates e caracteres invisíveis enganosos a definir; não usar nome para construir caminho. Regra proposta de igualdade de nomes de workspace: chave normalizada NFC + case folding Unicode definido com versão fixada, sem depender de locale Windows; persistir chave lógica/index exclusivo. Testar acentos, equivalência canônica e colisões. Nome de cofre não precisa ser único globalmente; identificador/rótulo de seleção não é identidade.
- Segredo de senha não segue normalização de nomes. Comparação e codificação definidas por 02; não truncar, aparar ou reformatar silenciosamente; mínimo, máximo de bytes e política de troca pendentes. Candidato 12 caracteres já no baseline SECURITY, não aprovado. Validação de tamanho antes de derivar e erro sanitizado; não persistir segredo nem permitir Debug/Clone de buffers.
- Criação de um cofre produz estado inicial consistente com um workspace padrão (nome candidato "Principal", localização de tradução a acordar) na mesma unidade de commit/publicação. Cada cofre aberto tem pelo menos um workspace e seleção válida; criar/renomear/selecionar requer sessão válida. Persistir seleção no próprio cofre, se aprovada; caso contrário derivar fallback determinístico por ID/ordem. Sem workspace de outro VaultId.
- Exclusão de workspace: recomendação MA-A04 é permitir somente workspace vazio, não último; exigir confirmação explícita e revisão esperada; se selecionado, escolher outro deterministicamente na mesma transação. Proibir exclusão em cascata de dados futuros. Se não for aprovada, ocultar operação na Foundation sem quebrar demais casos de uso. Exclusão física de cofre não oferecida inicialmente: apenas remover referência recente (não apaga arquivo), bloquear/fechar, usuário escolhe ação no SO. Nunca apagar arquivo original durante restauração por padrão. Exclusão segura de mídia/SSD não pode ser prometida.
- Configuração inválida: tema desconhecido usa modo seguro com aviso de compatibilidade; destaque fora do formato/contraste acordado volta à cor padrão; GUI faz validação de contraste e core valida domínio/formato das configurações. Não corrigir arquivo criptografado automaticamente em versão futura desconhecida. Distinguir configuração ausente de corrompida.
- Sem reutilização automática de credenciais entre cofres. Nenhuma operação interna é autorizada apenas por VaultId ou por mensagem da GUI: exige capacidade ativa vinculada à geração e à operação.

### 4.3 Metadados e privacidade bloqueada — proposta MA-A05

| Informação | Visível antes de autenticar? | Política |
|---|---|---|
| Tema/idioma/destaque globais | Sim | Configuração sem conteúdo do cofre |
| Nome do arquivo e caminho selecionado pelo usuário | Inevitável ao usar seletor do SO; limitar no app | Não registrar caminhos em logs; catálogo recente opcional; padrão sem histórico persistido ou com consentimento explícito |
| Nome interno do cofre/workspaces, data lógica, seleção e quantidade | Não | Nunca em catálogo, título de janela bloqueado ou notificação |
| Identificador público, versão, KDF, tamanho, cabeçalho | Só mínimo técnico indispensável a 02 | Tratar como não confiável antes de autenticação; limites de parsing e parâmetros; não renderizar como dados internos validados |
| Existência, tamanho e timestamps físicos | Observáveis pelo SO | Não prometer ocultação; documentar risco |
| Histórico detalhado, frequência/destino de backup internos | Não por padrão | Mostrar após autenticação, exceto seletor externo da própria restauração |
| Senha/chaves | Nunca persistir em claro ou enviar em resultados | Credencial entregue somente por fluxo específico a definir com 02, sem exposição de chaves à GUI; §5.4 |

Alternativas de catálogo: histórico prático em claro (vaza caminhos/rótulos), apelidos públicos opcionais (vazam associação), sem catálogo persistido (mais privado, porém usuário precisa escolher local). Recomendar opção sem catálogo persistido padrão, mantendo apenas configuração e seleção local momentânea; Direção/03 devem decidir como a tela inicial representa cofres. Caso haja histórico, explicitar que nomes de arquivos e caminhos são públicos, oferecer limpar histórico e evitar indexação de workspaces.

## 5. Contratos semânticos propostos — revisão conjunta obrigatória

Não são assinaturas Rust, schema SQL, protocolo de arquivo ou API congelada. Produtores: 01 define domínio e orquestração; 02 valida viabilidade e implementará portas após autorização; 03 valida consumo. A criação de tipos não implica aceitar exatamente estes nomes.

### 5.1 Envelope e resultados de comandos

| Elemento | Semântica |
|---|---|
| CommandId | Identificador efêmero de operação, gerado pelo coordenador; correlaciona progresso/resultado. Nunca derivado de segredo. |
| Target | Global, locator de cofre fechado, ou SessionRef (VaultId + geração + token interno opaco). |
| ExpectedRevision | Obrigatória para mutações de entidades/configuração interna sujeitas a disputa; conflito não sobrescreve alterações. |
| Cancellation | Sinal cooperativo; não equivale a rollback após commit. |
| Result | Success(payload, revision), Rejected(error), CancelledBeforeCommit, OutcomeUnknown(error/reconciliation_required). Exatamente um resultado terminal por comando aceito, observável no coordenador; UI pode descartar terminal obsoleto, não eliminar efeito no disco. |
| Progress | Fase enumerada, opcionalmente contagem/percentual verificável; nunca conteúdo, senha, caminho ou chave em diagnóstico. |
| Event | StateChanged, WorkspacesChanged, SettingsChanged, BackupChanged, OperationProgress, OperationFinished, LockRequested e RecoveryRequired; todos ordenados por sequência local e escopo. |

A geração da UI é distinta de revisão persistida. Ao bloquear, invalidar geração/capacidade imediatamente; qualquer retorno fora da geração atual é descartado antes de promover um estado visível. Token interno nunca é aceito como prova isolada de autenticação. Erros globais não incluem dados de sessão. Core gerencia snapshots sanitizados; UI não retém cópias antigas após mudança de estado. A aplicação não registra payload de comandos ou snapshots em logs.

### 5.2 Porta de persistência (core → storage)

| Operação | Entradas / precondição | Resultado / pós-condição |
|---|---|---|
| InspectLocator | Caminho escolhido; nenhuma sessão necessária | Descritor técnico mínimo não autenticado; não disponibiliza conteúdo nem prova identidade. Leitura limitada, validação de versão/limites, sem efeito destrutivo. |
| CreateVault | Novo destino exclusivo, nome validado, senha efêmera, política de recuperação, workspace inicial | Publicação de cofre íntegro apenas após commit de tudo; sessão opaca autenticada + snapshot inicial; falha pré-publicação limpa/quarentena temporário criptografado sem sobrescrever existente. |
| AcquireLocked | Locator existente | Lease exclusivo/identidade física confirmada; somente formato necessário; nenhuma chave residente; nenhum acesso a dados internos. |
| Unlock | Lease, credencial efêmera, contexto de operação | Autentica e valida metadados/vínculo de arquivo e versão; retorna capacidade opaca + snapshot em caso de sucesso, sem credencial. Se reabertura exige migração, não publicar sessão antes de consentimento/backup. |
| LoadSnapshot | Capacidade ativa | Dados consistentes do cofre, workspaces, seleção, configurações, revisão; visão lógica sem detalhes SQL. |
| CreateWorkspace / RenameWorkspace / DeleteEmptyWorkspace | Sessão ativa, dados validados, revisão esperada (agregado/entidade conforme operação) e confirmação na exclusão | Transação atômica, restrições de pertença/último/nome; novo snapshot/revisão após commit; conflitos rejeitados. |
| SelectWorkspace | Sessão e WorkspaceId do cofre, revisão | Seleção válida; se persistida, confirmação somente após commit. Repetir seleção atual não deve criar efeitos adicionais desnecessários. |
| UpdateVaultSettings | Sessão, patch parcial tipado e revisão | Alterações válidas como unidade, sem modificar outros grupos; novo snapshot. |
| ChangePassword | Sessão, reautenticação exigida (política de 02), nova credencial efêmera | Troca de credenciais atômica, nunca duas gerações parcialmente válidas; efeitos sobre backups antigos explicitados. Em dúvida de commit, voltar a recuperação, não repetir automaticamente. |
| ConsistentSnapshotForBackup | Sessão ou capacidade permitida para arquivo fechado após decisão de 02 | Snapshot criptografado consistente ou handle restrito; nenhum plaintext exportado; serializado com operações incompatíveis. |
| EndSession | Capacidade revogada; fila encerrada/drenada; motivo | Confirma fechamento de recursos, descarte de chave e conexão, liberação ou retenção apenas de lease sem chave, conforme lock/close; erro diferenciado de resultado indeterminado. |
| Reconcile | Lease exclusivo/autoridade de recuperação; nova autenticação quando necessária | Inspeciona estado persistido autenticado, revisão/versão e consistência; não inventa sucesso de comando anterior; retorna decisão explícita de reabrir ou restaurar. |

Contrato transacional: invariantes de domínio verificadas pelo core e reforçadas no adaptador; revisão esperada comparada dentro da mesma transação. Nunca reportar sucesso com dados ainda apenas em memória. Retorno significa commit conforme política de durabilidade acordada com 02; não prometer resistência a toda falha física. Para criar, migrar, restaurar ou mudar credencial, publicação atômica e recuperação de temporários dependem de formato/FS validados. Nenhuma sobrescrita ao detectar arquivo já existente, caminho trocado, alias ou colisão de IDs.

Idempotência: leituras sem mutação; lock em estado bloqueado/close em estado fechado são no-op com estado atual; repetição de seleção/configuração idêntica pode ser no-op sem incrementar revisão. Mutação com CommandId duplicado durante mesmo processo retorna mesmo terminal quando disponível (cache limitado sanitizado; não guarda payload sensível). Criação e restauração não são idempotentes por simples repetição; usar destino novo e período de reconciliação. Duplicidade após reset do processo é resolvida consultando banco/identidade e revisões; não prometer exactly-once entre crashes sem journal durável aprovado. Operação de resultado incerto bloqueia novas mutações até inspeção. Repetição de Unlock exige nova tentativa explícita, nunca reter senha anterior.

### 5.3 Preferências globais (core → app/adaptador acordado)

LoadGlobalSettings → configuração versionada validada ou Missing/UnsupportedVersion/Corrupt/IoFailure. Missing permite defaults em memória. Corrompida ou versão futura exige aviso e ação de reparo explícita, não overwrite automático. UpdateGlobalSettings(patch, expected_revision) → confirmação após substituição segura, preservando última versão íntegra quando possível; falhas mantêm estado anterior ou marcam aplicação apenas temporária na UI. ClearRecentLocators altera somente catálogo local, jamais banco. Fonte de horário, IDs, eventos OS e lock de instância são portas pequenas testáveis. Nenhuma lógica de credencial neste armazenamento.

### 5.4 Porta de recuperação (core → recovery; coordenação storage/crypto)

| Operação | Entradas / precondições | Resultado e falhas |
|---|---|---|
| CreateBackup | Sessão ativa (baseline proposto), destino escolhido, motivo manual/automático/pré-migração | Snapshot consistente criptografado, ID, data, tamanho/estado verificado (só na sessão); escrita em temporário e publicação após verificação. Falha nunca rotula cópia incompleta como válida. |
| ListBackups | Sessão ativa ou local selecionado para restauração | Histórico interno autenticado quando sessão disponível; descritor externo não autenticado claramente rotulado em estado fechado. |
| VerifyBackup | BackupRef/locator, credencial adequada por canal secreto, conforme formato | Distinguir verificação estrutural de autenticidade/integridade completa e compatibilidade/restaurabilidade. Não anunciar "verificado" sem indicar nível. |
| PlanRestore | Fonte, destino e modo (novo local/substituição explícita), credencial de backup, lease necessário | Plano resumido sanitizado: conflitos, versão, vínculo e consequências; token efêmero atrelado à identidade física, revisão, fonte, alvo e validade. Nenhuma alteração do original. |
| ApplyRestore | Plano válido, confirmação, fonte validada novamente, cofre de destino fechado e lease exclusivo | Restaurar em área temporária criptografada no mesmo volume de publicação; validar abertura/consistência com credencial; publicar de forma segura. Original preservado ou mantido acessível para rollback até confirmar restauração. Se não houver garantia de troca atômica do conjunto real, não oferecer substituição; só novo destino. |
| RecoverAccess | Cofre fechado/lease exclusivo, chave de recuperação individual válida, nova senha | Confirma identidade e atualiza proteção de credenciais como unidade; avaliar rotação e revogação. Ao sucesso permanecer bloqueado e exigir desbloqueio com nova senha; em falha, não alterar cofre originalmente válido. |
| RotateRecoveryCredential (se aprovado) | Sessão válida e reautenticação | Nova credencial por entrega única, aviso sobre backups antigos e revogação limitada aos artefatos atualizados. |
| RetentionCleanup | Política aprovada, destino sob controle, somente cópias gerenciadas reconhecidas e verificação prévia | Exclui apenas candidatos autorizados; nunca apagar última cópia válida conhecida, nem arquivos externos desconhecidos; falha de limpeza não invalida backup recém-criado. |

Chaves de dados, KEK, handles e detalhes de KDF nunca cruzam GUI. **Credencial de recuperação individual** (a entregue ao usuário) não é chave de dados: requer fluxo de provisionamento restrito, fora de DTO/evento público, com buffer efêmero exclusivo (sem Clone/Debug, sem log, sem clipboard automático). GUI coleta a senha e, se necessário, a credencial digitada pelo usuário apenas para transferência ao adaptador; core valida metadados/tamanho sem guardar valor. Proposta preferencial: 02 fornece mecanismo dedicado de entrega local protegida da credencial, sob escolha do usuário, sem retornar sua chave à GUI; por exemplo, avaliar artefato protegido por credencial independente guardado separadamente. 03 apresenta instruções e confirmação de guarda sem receber bytes de chave gerada. A forma concreta de entrega e uso precisa ser comprovada por 02: não presumir que um arquivo protegido é recuperável sem sua credencial independente. Nenhuma exceção autorizada para exibir chaves na GUI, embutir em snapshot ou persistir chave de recuperação em texto puro. Não exportar automaticamente para dentro do mesmo diretório do cofre. O formato, ACL, fluxo de entrega, momento de provisionamento, contorno de crash após commit e antes da entrega/confirmação, e forma de reemitir/rotacionar com reautenticação são bloqueadores de contrato. Criação deve informar explicitamente recuperação não provisionada em caso incompleto, sem alegar sistema recuperável até confirmar; proposta de permitir retomada protegida. Não persistir senha/chave de recuperação em texto puro. A guarda da credencial pelo usuário deverá seguir o mecanismo protegido proposto e validado por 02, separado do backup. Nenhuma chave universal, envio ao desenvolvedor ou recuperação sem credencial válida.

Backup automático: baseline propõe 24h enquanto app roda, retenção 7 diários/4 semanais/3 mensais e pré-migração. Recomendação para 01: avaliar somente quando cofre está desbloqueado e coordenação permite snapshot; registrar último backup bem-sucedido e próximo vencimento apenas no cofre; se bloqueado/offline de mídia/sem espaço, adiar até próximo desbloqueio elegível, não armazenar senha para agendar nem despertar máquina. Catch-up: uma execução quando vencido, não dezenas acumuladas; após falha, aviso com retry moderado, sem loop. Sem serviço Windows. Política temporal/retentiva, verificação e possibilidade de cópia criptografada de cofre fechado precisam de aprovação 02/00. 02 deve definir credenciais antigas de backups e efeitos de rotação; recuperar senha atual não torna backup antigo automaticamente acessível com a nova.

### 5.5 Contrato GUI (03) / aplicação (01)

| Comando de intenção da GUI | Resultado visual |
|---|---|
| Choose/Open(locator), Create(params/secret), Unlock(secret) | Tela de autenticação/processamento; sucesso abre ambiente com snapshot; erro seguro sem carregar conteúdo protegido |
| Lock, Close, Switch(locator) | Remoção imediata de snapshot interno; bloqueando/fechando até confirmação; troca só após fechar anterior |
| Workspace create/rename/select/delete | Tela de workspace recebe snapshot/revisão atual; Conflict pede recarregar; confirmação destrutiva quando aplicável |
| SaveGlobal / SaveVaultSettings | Confirmação somente após persistência; seleção de tema do SO é evento externo; aviso se apenas temporário |
| Backup/Verify/PlanRestore/ConfirmRestore/Recover | Modal ou tela com estágios e possibilidade de cancelar apenas fases seguras; avisos de credenciais antigas/irreversibilidade |
| Cancel(command_id) | Pedido de cancelamento cooperativo; terminal real distingue transação já confirmada de cancelada |
| SystemSuspend / SessionLock / Resume / Shutdown | Entradas do app/plataforma (não comandos controláveis pela GUI); prioridade de segurança |

UI não executa SQL, não resolve caminhos por nome de entidade, não mantém banco/chaves, não altera domínio local como confirmado. Painel de confirmação de exclusão/restauração deve mostrar alvo sem expor conteúdo em estado bloqueado. Nenhum clipboard automático de senha; 03 revisará política de copiar/colar e acessibilidade sem guardar histórico ou prometer limpeza de clipboard externo. A GUI identifica respostas obsoletas por generation/command id e elimina nomes, dados, listas, seleções, formulário, foco sensível, overlays, previews e mensagens em lock/close; reduzir cópias de segredo na interface, inclusive mecanismos de Debug/log/panic. Limpeza de memória é mitigação, não garantia absoluta contra captura do processo.

### 5.6 Taxonomia de erros sanitizados

| Código semântico | Comportamento público | Efeito |
|---|---|---|
| ValidationFailed / Conflict / NotFound | Campo inválido ou dados mudaram; recarregar | Sem commit da mutação rejeitada |
| CredentialRejectedOrIntegrityUnknown | Não foi possível autenticar este cofre/backup; conferir credencial/arquivo | Nunca distinguir senha de falha criptográfica quando backend não prova diferença; sem acesso |
| IntegrityFailed / UnsupportedFormat / MigrationRequired | Arquivo não validado, versão não suportada ou atualização requerida (só quando determinável com segurança) | Sem abertura indevida, sem conversão silenciosa |
| Busy / AlreadyOpen / LeaseUnavailable | Operação em andamento / arquivo em uso | Não forçar lock de outro processo |
| AccessDenied / StorageFull / IoFailure | Sem permissão, espaço ou I/O; orientar local sem caminho no diagnóstico | Rollback confirmado ou estado incerto |
| CancelledBeforeCommit | Operação cancelada | Sem efeito publicado; remover/quarentenar temporário seguro |
| OutcomeUnknown / RecoveryRequired | Resultado não confirmado; não repetir; reabrir/validar | Revogar sessão, bloquear mutações até reconciliação |
| CloseUnconfirmed / LockUnconfirmed | Conteúdo ocultado, proteção/fechamento ainda não confirmados; ação segura | Impedir troca/novo acesso, escalar encerramento |
| BackupUnavailable / BackupVerificationFailed | Cópia indisponível/inválida; verificar destino ou credencial | Não apagar backups válidos |
| InternalFailure | Falha inesperada, referência de suporte local sanitizada | Fail closed, nunca expor stack/segredo |

Erro público contém categoria, indicação de retry ou recuperação, ID de operação e se estado pode ser incerto. Backend mapeia exceções sem passar texto cru de SQL/Win32/KDF; dados de diagnóstico técnicos só códigos allowlist, fase e cronologia, sem credenciais, conteúdo, caminho, nomes internos ou dumps. Não tratar corrupção como ausência de cofre. Em autenticação falha, atraso progressivo apenas mitigação da UI, não proteção contra ataque offline; 02 define limites de KDF e política de tentativas. Erro de segurança nunca autoriza fallback para banco em claro.

## 6. Máquina de estados — proposta MA-A06/MA-A07

### 6.1 Estados estáveis e transitórios

- NoVault: sem lease, sessão, chave ou snapshot interno.
- Locked: locator/lease exclusivo opcional conforme política proposta (reter lease enquanto aberto/bloqueado); sem sessão de leitura ou material de chave.
- Unlocked: lease, sessão opaca válida, snapshot autenticado, comandos internos permitidos.
- Creating, Opening, Unlocking, Locking, Closing, Switching: estados transitórios com operação única e identidade esperada.
- RecoveryRequired: estado protegido, nenhuma leitura/mutação normal; lease se seguro conservá-lo, operação de recuperação/reconciliação explícita.
- Terminating: entradas novas recusadas, UI ocultada e trabalho drenado/encerrado.
- Busy é subestado de Unlocked ou de operação transitória, não sessão adicional. Recovering/Restoring pode operar com destino bloqueado/fechado e lease exclusivo, sem projetar dados de cofre.

```mermaid
stateDiagram-v2
    [*] --> NoVault
    NoVault --> Creating: criar
    Creating --> Unlocked: commit + autenticação
    Creating --> NoVault: cancelou antes de publicar
    NoVault --> Opening: abrir
    Opening --> Locked: lease válido
    Opening --> NoVault: falha segura
    Locked --> Unlocking: senha
    Unlocking --> Unlocked: sucesso
    Unlocking --> Locked: erro ou cancelamento
    Unlocked --> Locking: bloqueio
    Locking --> Locked: chave liberada
    Unlocked --> Closing: fechar / trocar
    Locked --> Closing: fechar / trocar
    Closing --> NoVault: liberou recursos
    Creating --> RecoveryRequired: publicação incerta
    Unlocking --> RecoveryRequired: inconsistência
    Locking --> RecoveryRequired: fechamento incerto
    Closing --> RecoveryRequired: fechamento incerto
    Unlocked --> RecoveryRequired: commit incerto
    Locked --> RecoveryRequired: restaurar / recuperar
    RecoveryRequired --> Locked: reconciliação autenticada
    RecoveryRequired --> NoVault: fechamento confirmado
```

Diagrama resume transições principais; tabela define cancelamento e prioridade. Switching é intenção coordenada, não duas sessões. A sessão será desativada antes de Closing na troca. Terminating pode ser alcançado de qualquer estado e é detalhado abaixo.

### 6.2 Tabela normativa proposta

| Estado + entrada | Condição/efeito | Próximo estado |
|---|---|---|
| NoVault + criar | Validar destino novo, obter exclusividade, inicializar dados/transação, autenticar; publicação confirmada; segredo descartado | Creating → Unlocked (ou Locked se criação foi bem-sucedida, mas usuário pediu lock/cancelamento tardio); falha pré-publicação → NoVault |
| NoVault + abrir | Inspecionar versão/limites, obter lease por identidade física, nunca autenticar só por caminho | Opening → Locked; falha → NoVault |
| Locked + desbloquear | Uma tentativa; worker recebe credencial única; fase KDF não bloqueia UI; validação de integridade e revisão antes de snapshot | Unlocking → Unlocked; rejeição/cancelamento → Locked; inconsistência comprovada → RecoveryRequired |
| Unlocked + operação normal | Exigir sessão/generation/revision; serializar; sucesso somente após commit | Unlocked; falha conhecida mantém estado, unknown → RecoveryRequired |
| Unlocked/Unlocking/Creating + bloquear, timeout, suspend, sessão Windows bloqueada | Revogar geração, ocultar conteúdo e recusar novos comandos imediatamente; sinalizar worker; desfazer antes do commit ou concluir fase já irreversível | Locking → Locked se cofre existente/publicado e recursos encerrados; NoVault se nada publicado; RecoveryRequired se incerto |
| Locked + bloquear | No-op | Locked |
| Unlocked/Locked + fechar | Revogar geração; cumprir protocolo de encerramento, liberar lease | Closing → NoVault; erro incerto → RecoveryRequired |
| Qualquer estado aberto + trocar | Capturar apenas locator destino validado, sem senha; revogar sessão anterior; close; não abrir destino até confirmação | Switching → Closing → NoVault → Opening → Locked; falha anterior cancela troca; falha novo deixa NoVault |
| NoVault/Locked + restore/recover | Exclusividade e plano/credencial conforme §5.4, sem sessão interna | RecoveryRequired/subestado de recuperação → Locked (ou NoVault em cancelamento sem alvo aberto) |
| RecoveryRequired + reconcile | Inspeção/autenticação explícita, sem sobrescrita automática; UI sem dados | Locked ou NoVault somente se recursos e estado confirmados |
| Qualquer + shutdown | Bloquear entradas, revogar geração; remover conteúdo; pedir cancel ou finalizar fase de commit, fechar adaptadores e lease | Terminating → encerrado após confirmação ou encerramento de emergência documentado |

### 6.3 Cancelamento, falha, bloqueio e energia

- Antes da fronteira de commit: cancelamento cooperativo implica rollback confirmado/nenhuma publicação. Durante commit não cancelável: registrar solicitação e aguardar decisão real; se commit confirmado, terminal é sucesso (mesmo se UI já ocultou). O core não mata thread para simular cancelamento e nunca promete reversão de fato consumado.
- Após lock request: UI já não pode revelar dados nem habilitar operação sensível. Tarefas enfileiradas são canceladas; worker recebe sinal prioritário para encerrar sessão. Guarda de chave e conexão permanecem somente tempo necessário para terminar rollback/commit com segurança. Locked significa fechamento confirmado **não apenas UI coberta**. Divergência leva LockUnconfirmed/RecoveryRequired ou encerramento de emergência; nenhum acesso ao próximo cofre.
- Proposta de tempo: inatividade de 5 min (configurável conforme 00/02; não aprovada), contagem monotônica de última interação humana válida dentro do app; atividade de backup/background não reinicia contador. Ao minimizar, perda de foco: avaliar lock imediato vs timeout; recomendar timeout sem reset automático por eventos artificiais. No Windows session lock, logoff, suspend/hibernate, revogar de imediato; resume volta bloqueado sem auto-unlock. Eventos de SO são best effort; suspensão abrupta pode interromper processo antes de limpeza; não alegar proteção contra captura de RAM, hibernação ou dump. 03/app avaliar integração Win32, incluindo notificações de sessão e energia [R8,R9].
- Encerramento normal: tempo limite inicial proposto de 5 s para drenagem, após esse prazo UI não deve dizer que cofre está bloqueado; manter espera segura/aviso ou oferecer encerramento emergencial com risco de recuperação. Confirmação do usuário quando SO permite; shutdown forçado do Windows pode impedir espera, então não depender de rotina final para durabilidade. No reinício fazer checagem de consistência do adaptador e eliminar temporários somente após validação. Nenhuma repetição de mutação por timeout.
- Alteração de arquivo externa, volume removido, disco cheio ou falha no commit: interromper mutações, esconder conteúdo em resultado incerto; recuperar via inspeção autenticada/backup. Nunca criar novo banco vazio obedecendo a caminho de arquivo perdido. Escrita sem commit confirmado não aparece confirmada. Falha de backup sem comprometimento do cofre pode voltar a Unlocked com aviso; se falha de integridade do cofre, não continuar.

### 6.4 Instâncias simultâneas — proposta MA-A07

Alternativas: permitir múltiplos processos/cofres simultâneos (maior flexibilidade, reúne mais chaves e coordenação difícil); single-instance absoluto do sistema (conflito entre usuários distintos); uma instância por usuário/sessão + lease exclusivo do arquivo (equilíbrio). Recomendar terceira opção: single-instance por usuário Windows, escopo entre sessões do mesmo SID sujeito a validação de ACL e namespace; segundo lançamento informa "aplicativo já aberto" e encerra sem iniciar fluxo de escrita/repassar senha. Sem IPC obrigatório para Foundation; eventual ativação da primeira janela é melhoria opcional autenticada/local. Não confiar apenas em mutex: processos de diferentes usuários e aliases de caminho ainda podem atingir mesmo arquivo.

Armazenamento deve obter exclusividade por identidade física (volume + file ID/handle ou estratégia robusta para layout multiarquivo), antes de leitura autenticada/gravação e enquanto cofre estiver Locked/Unlocked. 02 avaliar locking nativo e do motor, incluindo LockFileEx [R7] como candidato, limites de hardlinks, reparse points, rename, TOCTOU, snapshots e compartilhamento. Lock de byte range não protege acesso via todo mecanismo de mapeamento/terceiro; é coordenação entre instâncias cooperantes, não fronteira criptográfica. Nunca confiar em existência de arquivo .lock como propriedade: empregar recurso liberado pelo SO quando processo termina e lidar com recuperação de estado. Não forçar desbloqueio por apagar marcador. Rejeitar UNC/rede, reparse points ou volume sem garantias até testes/decisão de 02; backup em mídia externa avaliado separadamente. Na Foundation, propor NTFS local para armazenamento primário; mover/restaurar de outro volume via cópia criptografada + validação, não renomeação supostamente atômica entre volumes. Sem escrita concorrente do mesmo cofre/linhagem conhecida em múltiplos processos; cópia externa em outro caminho não constitui novo ID e pode divergir, limite explicitado.

## 7. Estratégia de testes futuros e critérios de aceite

Todos os testes abaixo estão **pendentes**. Não há execução funcional nem benchmark nesta revisão. Dados, caminhos e credenciais exclusivamente sintéticos. A matriz detalha critérios observáveis e não representa comprovação absoluta de segurança. Após MA-FND-004, ajustar números e ambiente aprovados, registrar casos/scripts, versão, execução, saídas, hashes dos artefatos e falhas sem dados sensíveis.

### 7.1 Unitários de domínio/coordenador (01)

Mocks são adaptadores simulados com memória exclusivamente em processo de teste, nunca alternativa de persistência da release. Injetar relógio monotônico e civil, fonte de ID determinística, fake de sessão com contador de recursos, fake de persistência com revisão/commit e fake recovery com pontos de falha. Fake não prova criptografia nem durabilidade do disco.

| ID | Cenário | Critério objetivo |
|---|---|---|
| U01 | Nome vazio, máximo ±1, Unicode NFC/colisões, controles | Todos os vetores válidos aceitos e inválidos rejeitados; nome não usado como caminho |
| U02 | IDs; dois cofres com mesmos nomes/workspaces | IDs de tipos distintos; workspace A nunca aceito na sessão B; colisões simuladas não sobrescrevem |
| U03 | Criação/default e seleção | Exatamente um workspace inicial e seleção válida; falhar criação sem deixar estado exposto |
| U04 | Renomear/excluir | Nome duplicado, exclusão do último/não vazio e revisão obsoleta rejeitados; seleção remanejada atomicamente se exclusão aprovada |
| U05 | Configuração global e interna | Persistir apenas campos permitidos; erro de configuração futura preserva original; tema válido/padrão explícito |
| U06 | Máquina de estados | Cobrir todos os arcos e comandos proibidos; nenhum comando sensível aceito sem sessão ativa |
| U07 | Gerações/concorrência | Simular A→lock→B e retorno tardio de A; zero estado/resultado de A aplicado em B; um escritor ativo; capacidade limitada |
| U08 | Cancelamento antes, durante e depois de commit | Pré: sem mutação; durante: resultado real; pós: sucesso não convertido em cancelado; uncertain → proteção |
| U09 | Relógio/inatividade | Limiar aprovado exato com fake monotônico; alterar hora civil não reinicia timeout; background não estende sessão |
| U10 | Falha ao bloquear, suspender, fechar | Capability invalidada imediatamente; não declarar Locked nem abrir B antes de recurso liberado; transição protegida |
| U11 | Revisão e repetição | Duplicate CommandId não duplica efeito no processo; revisão divergente não sobrescreve; overflow não faz wrap |
| U12 | Sanitização | Injetar sentinelas de segredo, nome e caminho em erro bruto; zero ocorrências em erros, eventos e logs públicos; handle/chave indisponíveis em DTO |
| U13 | Agendamento de backup | Relógio fake atravessa vencimento, lock e período desligado; um catch-up elegível; falha não apaga cópia anterior |
| U14 | Máquina de estados por sequências geradas | Gerar sequência reprodutível de pelo menos 1.000 cenários sintéticos por seed registrada, incluindo eventos inesperados; invariantes sempre preservadas |

### 7.2 Integração com adaptadores simulados e reais (01/02/03)

| ID | Caso | Critério futuro e dono principal |
|---|---|---|
| I01 | Grafo/compile boundaries | cargo metadata confirma apenas arestas aprovadas, zero ciclos; core compila/testa sem Iced e sem dependência do driver SQL; 01 |
| I02 | Crash durante create/rename/schema/credenciais | Injetar falha em cada fronteira de publicação/commit; após reinício, versão anterior ou nova consistente, sem arquivo existente sobrescrito; 02 |
| I03 | Autenticação e integridade | Senha/chave errada, alteração de cabeçalho, página, backup e parâmetros rejeitados sem snapshot; parsers limitados; 02 |
| I04 | Isolamento e arquivos auxiliares | Em dois cofres, cruzar credenciais, IDs/sessões e destino; rejeitar; varrer fixtures de banco, WAL/journal, temporários, backup e logs por sentinelas sem plaintext; 02 |
| I05 | Backup consistente/restauração | Alterações concorrentes controladas; cópia tem revisão consistente; restaura em novo caminho com dados esperados; original byte a byte preservado quando restauração falha; 02 |
| I06 | Recuperação/rotação e backups antigos | Recuperação com chave válida e nova senha; inválida não muda credenciais; verificar matriz de senhas/chaves atuais/antigas em backups, conforme política aprovada; 02 |
| I07 | Backup automático/retenção | Simular vencimento, falta espaço, ausência mídia, relógio, destino conflitante; não apagar última cópia válida, verificar critérios de limpeza; 02 |
| I08 | Falha real de I/O e commit incerto | Disco cheio, permissão negada, remoção volume; rollback ou estado RecoveryRequired; nenhum retry automático destrutivo; 01/02 |
| I09 | Retorno atrasado e UX | Simular KDF/I/O 2 s e 30 s; janela responde, cancelamento seguro, lock sem exposição da sessão; benchmark real em W03; 01/03 |
| I10 | Mutações concorrentes | Duas ações com mesma revisão; uma efetiva, outra Conflict/no-op conforme contrato; não perder atualização; 01/02 |
| I11 | Recuperação de provisionamento | Interromper após criação e antes de confirmar guarda/exportação da credencial; cofre permanece consistente, estado de recuperação incompleta explicitado; 02/03 |
| I12 | Regressão de contrato | Suite de casos de uso usa mesmas expectativas em mock e adaptador real; adaptadores respeitam erros sem texto bruto; 01/02/03 |

### 7.3 Homologação Windows (após integração MA-FND-009)

| ID | Caso | Critério futuro |
|---|---|---|
| W01 | Build limpo offline e MSRV | Todos os comandos §3.2 com exit code 0; MSRV comprovado ou reajustado; compilação e árvore aprovadas; repetir duas vezes e registrar comparação de hash |
| W02 | Uso final offline | Windows x64 aprovado, conta padrão e sem ferramentas de dev/rede; abrir app, criar, fechar, reiniciar, recuperar e restaurar usando artefato distribuído; sem tentativas de rede imputáveis ao app |
| W03 | Responsividade | Em hardware de referência (candidato PC de Koda, especificação a confirmar), sob carga de KDF/I/O simulada e real: medir fila/event loop; proposta p95 de resposta visual a ação ≤100 ms em 100 eventos, nenhuma janela "não respondendo" e lock visual ≤100 ms após evento recebido; meta sujeita à medição |
| W04 | Bloqueio/suspensão/logoff/shutdown | Testar lock manual, inatividade, troca de usuário, Windows+L, suspender/hibernar, retomar; nenhum snapshot visível ao retomar, pedir senha; documentar casos de SO sem notificação; fechamento incerto nunca apresentado como sucesso |
| W05 | Instâncias e aliases físicos | Segundo processo da mesma conta e de outra conta, caminhos alternativos/hardlink, reparse point e arquivo movido; apenas uma capacidade exclusiva de escrita, nenhum contorno conhecido em cenário homologado |
| W06 | Crash e energia | Terminar processo em fases de commit/publicação em ambiente descartável; reiniciar e verificar consistência anterior/nova; simular energia com laboratório apropriado, não confundir kill de processo com falha elétrica |
| W07 | Filesystem e mídia externa | NTFS, caminhos Unicode/longos, espaço insuficiente, destino existente, ACL, mídia removida e volumes distintos; política suportada respeitada, sem overwrite indevido |
| W08 | GUI Adaptive | Claro/escuro/sistema, destaque invalidado ou corrigido conforme decisão; teclado, foco, DPI (100/150/200% candidatos) e redimensionamento; contraste e acessibilidade conforme critérios 03 |
| W09 | Distribuição/licenças/segurança | Inventário completo de dependências e assets de release, avisos de licença, SBOM, SHA-256; zero pacote/licença ou vulnerabilidade crítica/alta sem decisão explícita registrada pela Direção; verificação de runtime/assinatura |
| W10 | Recuperação completa | Backup manual e automático, histórico, verificação, restauração e redefinição por chave em máquina offline diferente; todos os critérios aprovados demonstrados com fixtures; original preservado |
| W11 | Privacidade visual e logs | Buscar sentinelas em UI após lock/close/erro e artefatos gerados; nenhum conteúdo interno/log secreto; relatar exposição residual de memória/SO/nomes físicos |

Para todos: falhas de segurança, isolamento, perda indevida de dados, contrato incoerente, restore inválido ou impossibilidade de funcionamento offline bloqueiam homologação. Desempenho, licenças e risco residual precisam de evidências e decisão expressa, não aprovação implícita. Dados reais só após homologação e revisão de segurança. Matriz é cumulativa com as de 02/03, eliminando duplicatas por ID de integração, nunca descartando cenários.

## 8. Licença, dependências e manutenção — proposta MA-A08

Apache-2.0 permanece recomendação para o código próprio: permissiva, permite distribuição/modificação comercial e contém concessão de patentes expressa com condições; requer conservar avisos aplicáveis e identificar modificações conforme termos [R10]. MIT [R11] é alternativa mais curta e permissiva, sem a mesma cláusula expressa de patentes; licenciamento dual Apache-2.0 OR MIT é opção comum se a Direção desejar flexibilidade, mas precisa decidir as condições de contribuição. Nenhuma licença final aprovada; a compatibilidade das dependências não decorre apenas da licença do código próprio. Para empresa/redistribuição, revisar obrigações jurídicas de cada componente com responsável qualificado.

- 01: inventorizar crates próprios, dependências diretas/transitivas, opcionais ativadas, build e dev, fontes git e dependências nativas, features/target de release; verificar toolchain, duplicação de crates e histórico de atualização.
- 02: avaliar SQLCipher/SQLite/rusqlite e respectivos backends criptográficos (inclusive C/SDK/DLL, licenças, condições de link e distribuição), Argon2id/zeroize/UUID candidatos. Não escolher componentes no 01 sem parecer; exigir manutenção, revisão de segredos e benchmark.
- 03: verificar Iced 0.14.0 e transitivas, renderer, fontes, ícones, imagens, arquivos de licença e redistribuição; assets podem demandar regras diferentes do código.
- 00: decidir licença e política de dependências (allowlist, exceções documentadas e responsável). Verificar direito de redistribuição e obrigação de NOTICE/atribuição/código-fonte quando aplicável; não assumir compatibilidade de licenças copyleft ou comercial.
- Ferramentas candidatas futuras: cargo metadata/tree, cargo audit (base de advisories atualizada em máquina de desenvolvimento), cargo deny para política e licenças, SBOM. Não instalar nesta fase. Preparar relatório com nome, versão, origem, checksum, licença SPDX, features, transitivas, vínculo nativo, risco e decisão. Uma base de advisories offline é datada; registrar data e não prometer segurança atual se desatualizada. Sem rede no app; auditoria/desenvolvimento é processo separado.
- Após aprovação inserir LICENSE, NOTICE quando aplicável, inventário THIRD_PARTY_NOTICES, campos license do workspace herdados, política CONTRIBUTING e SECURITY. Proibir publicação antes da aprovação da licença, revisão dos componentes e autorização de release.

## 9. Riscos e mitigação

| Risco | Mitigação proposta | Residual / responsável |
|---|---|---|
| Risco de conteúdo em claro em temporários/diagnóstico | Adapters criptografados, erros allowlist, verificação de artefatos; sem fallback | SO/memória e dumps; 02 |
| Bloqueio visual sem revogar capacidades | Gerações invalidadas, encerramento confirmado, UI limpa, fail closed | Suspensão abrupta; 01/02/03 |
| Gravação interrompida, disco cheio | Transações e publicação verificada, fault injection, reconciliação | Falha física/FS; 02 |
| Restaurar errado/sobrescrever | Planejar, validar, lease, novo destino preferencial, preservar original | Mídia externa/reparse points; 02 |
| Senha fraca ou brute force offline | KDF calibrada e bibliotecas consolidadas, orientação de senha | Ataque offline não controlável pela UI; 02 |
| Perda de senha e chave; backups incompletos | Credencial individual, guarda separada, verificação e backup externo | Perda simultânea pode ser irreversível; 02/03 |
| Vazamento de catálogo e metadados | Minimização/consentimento, nomes internos cifrados | Nome/tamanho/timestamp no SO; 01/02 |
| Concorrência e alias | Guard de instância + lease físico e validação | Processos não cooperantes, cópias externas; 02 |
| Rollback de arquivo antigo válido | Versões/revisões e histórico quando possível; instruir validar backup | Sem âncora confiável externa não garantir detecção universal; 02 |
| MSRV/ABI/renderer incompatível | Target MSVC, pin e testes em ambiente limpo | Dependências e drivers ainda desconhecidos; 01/02/03 |
| UI e worker fora de sincronia | ID/generation/revisão, terminal real, prioridade para lock | Bugs de implementação; 01/03 |
| Mudança unilateral de contratos | Revisão versionada dos três departamentos e 00 | Bloqueia MA-FND-005+ até decisão |
| Supply chain/licença inadequada | Revisão de transitivas, nativos, features e SBOM | Sem árvore final não há parecer conclusivo |
| Promessa de segurança excessiva | Threat model, evidência com escopo, comunicar limites | Malware/SO comprometido fora das garantias |

## 10. Decisões pendentes e handoff técnico

As seguintes propostas requerem resposta formal. IDs abaixo são desta especificação e devem virar ADR/MA-DEC somente depois da aprovação da Direção.

| ID | Decisão solicitada | Recomendação R01 | Participantes |
|---|---|---|---|
| MA-A01 | Nomes, edição, resolver, toolchain, MSRV, Windows/arquiteturas | Manter nomes; Rust 2024/resolver 3; build 1.100.1 candidato; MSRV ≥1.88 a provar; Win11 x64 inicialmente | 00/01/02/03 |
| MA-A02 | Distribuição/build offline | ZIP portátil, deps vendorizadas, conta padrão, hash/SBOM, configuração por usuário | 00/01/02/03 |
| MA-A03 | IDs, nomes, normalização, revisões, workspace padrão | UUID v4 candidato, nomes 1–80, NFC + case folding, default "Principal", revisões de commit | 00/01/02/03 |
| MA-A04 | Exclusão e seleção | Só workspace vazio não último com confirmação; nenhuma exclusão física de cofre; seleção persistida interna | 00/01/02/03 |
| MA-A05 | Catálogo/metadados e preferências | Sem histórico persistido por padrão, rótulos internos apenas desbloqueados, global vs cofre separado | 00/01/02/03 |
| MA-A06 | Auto-lock e ciclo de vida | 5 min candidato, lock na troca/suspensão/session lock, sem auto-unlock; fechamento confirmado; timeout 5 s candidato | 00/01/02/03 |
| MA-A07 | Concorrência, paths e FS | Uma instância por usuário e um cofre aberto; lease físico exclusivo; NTFS local; negar rede/reparse até validação | 00/01/02 |
| MA-A08 | Licença/política da cadeia | Apache-2.0; auditoria conjunta de código, nativos e assets antes de publicar | 00/01/02/03 |
| MA-A09 | Stack, senha, credenciais e formato | 02 recomenda banco/KDF/libs/versões/limites; confirmar canal de recuperação sem chave de dados na GUI e provisão incompleta | 00/02 + 01/03 |
| MA-A10 | Backups/restauração | Avaliar 24h, retenção baseline, pré-migração; somente quando desbloqueado inicialmente; novo destino preferencial, validação antes de substituir | 00/02 + 01/03 |
| MA-A11 | Convenções do contrato e runtime | Portas §5; worker dedicado, filas limitadas/cancelamento, erros e IDs; sem tipos concretos; revisar exceções | 00/01/02/03 |
| MA-A12 | Validação e acessibilidade | Aprovar matriz, Windows exato, gates e orçamento de latência, fluxo de recuperação, limites de UI; Iced 0.14.0 candidato, design final por 03 | 00/01/02/03 |

### 10.1 Para 02 — Cryptography & Storage (MA-FND-002)

Encaminhar por 00, junto a §§2,4,5,6,7. Perguntas de bloqueio de integração:
1. O grafo storage → core/crypto e recovery → core/storage/crypto permite um lease único, snapshot consistente e fechamento de todos os recursos? Quais handles são thread-affine? Qual interface opaca é possível?
2. Qual stack e versão, features, dependências nativas, MSRV efetivo, toolchain MSVC e condições de redistribuição? Qual modelo de storage/layout/FS, travas, aliases e durabilidade suporta create/commit/migração e restore sem sobrescrita?
3. Como separar falha de autenticação, corrupção e versão sem vazar segredo? Quais erros e fases podem ser cancelados, quais exigem reconciliação? Como confirmar lock real em falha de I/O?
4. Quais metadados técnicos precisam ser públicos? IDs internos/restauração e schema/revisões são suportados? Como evitar abertura de cópia antiga/duplicata quando identificável?
5. Qual entrega de credencial de recuperação sem chave de dados na GUI, guarda separada, política de crash após criação, rotação e credenciais antigas? Como reautenticar troca de senha?
6. O backup pode ocorrer bloqueado sem senha ou devemos adiar? Como verificar tipos de backup, retenção, restauração em novo destino e substituição? Aceitar políticas candidatas somente após revisão.
7. Propor critérios reais de benchmark KDF, locks, storage, migração/restore, recursos e integração de teste. Informar divergências do contrato por seção e alternativa.

### 10.2 Para 03 — GUI & User Experience (MA-FND-003)

Encaminhar por 00, junto a §§2.3,4.3,5.5,6,7.
1. Wireframes para NoVault, Locked, Unlocked, Creating/Opening/Unlocking/Locking/Closing, RecoveryRequired, Terminating e progressos; indicar ausência de histórico padrão ou opção de catálogo consentido. Sem conteúdo interno durante lock.
2. Como representar comando cancelável, commit não cancelável, resultado incerto, fechamento não confirmado e retorno obsoleto? Nenhum unlock/troca até confirmação anterior.
3. Propor integração Iced 0.14.0 ou alternativa de versão, MSRV/features/renderer, eventos Windows, worker e bridge de mensagens sem core depender de Iced. Validar limpeza de estado após geração revogada.
4. Como minimizar cópias de senha e coleta de credencial de recuperação, sem receber chave de dados? Alinhar exportação/fluxo de guarda separada com 02; nenhuma senha em clipboard automático/log/estado persistente. Confirmar limitações de campos e acessibilidade.
5. Configurações globais vs internas, contraste do destaque, temas e idioma, estado do workspace/default/remoção, avisos claros de recuperação/destruição e conflito; sugerir política de minimizar/perda de foco e critérios Windows DPI.
6. Informar licenças de assets e ferramentas, limites de UI/controladores e divergências. Não alterar código/contrato antes de MA-FND-004.

### 10.3 Handoff resumido à Direção 00

**Estado: especificação entregue — aguardando revisão.**

- MA-DEC-001 a 009 preservadas; nenhuma decisão nova aprovada e nenhum contrato homologado.
- Entrega única: MA-FND-001-R01-ARCHITECTURE.md. Fonte de base identificada por nome/hash em §1.1. Originais intactos; nenhum manifesto/código/tarefa compartilhada alterado.
- Recomendações de maior impacto: manter o workspace atual; core sem dependência de Iced/SQL; um coordenador por processo e cofre ativo; lock por geração + encerramento real; persistência transacional; restauração segura; política de histórico e licença conservadoras; Rust 2024/resolver 3, versão de build/MSRV candidatos.
- Encaminhar perguntas §§10.1–10.2 aos respectivos chats; MA-FND-004 deve comparar três entregas e resolver MA-A01 a MA-A12. Especialmente bloquear aprovação de contratos até 02 confirmar entrega da credencial de recuperação, locking/commit incerto/restauração e 03 confirmar fluxo assíncrono e limpeza de UI.
- Koda precisa decidir: plataforma/distribuição, exclusão/workspace default/catálogo, timeout e instâncias, licença, política de recuperação após parecer 02/03. Não exigir escolha de bibliotecas diretamente do usuário sem parecer técnico consolidado.
- Após revisão, 00 deverá registrar decisões aceitas/rejeitadas, divergências e revisão R02 se necessária. Somente autorização separada permite implementação das tarefas 005–010.

### 10.4 Arquivos a atualizar depois de aprovação (não modificados agora)

| Caminho | Atualização prevista / dono |
|---|---|
| docs/DECISIONS.md, docs/TASKS.md, docs/ROADMAP.md | 00 aprovar decisões com IDs/data e mudar estado real de tarefas |
| docs/ARCHITECTURE.md, docs/CONTRACTS.md | 00 coordena com 01–03: grafo, sessão, portas, erros e eventos homologados |
| docs/PRODUCT.md, README.md | 00 adequar escopo, política de exclusão/catálogo, requisitos Windows, build e uso offline |
| docs/SECURITY.md, docs/STORAGE_FORMAT.md, docs/RECOVERY.md, docs/THREAT_MODEL.md | 02, com 00/01/03: formato, chaves, vida útil, credenciais, armazenamento, recuperação, riscos aprovados |
| docs/DESIGN_SYSTEM.md | 03: tokens e fluxos revisados, acessibilidade e comportamento de lock |
| docs/VALIDATION.md | 00/01/02/03: critérios integrados, ambiente e evidência |
| AGENTS.md, CONTRIBUTING.md, SECURITY.md, CHANGELOG.md | 00: políticas e mudança documental quando autorizada |
| Cargo.toml, app/Cargo.toml, crates/*/Cargo.toml, rust-toolchain.toml, Cargo.lock, .cargo/ | 01/02/03: apenas após stack aprovada E autorização de alteração/implementação |
| LICENSE, NOTICE se aplicável, THIRD_PARTY_NOTICES | 00 com departamentos: somente após aprovação e inventário |
| app/, crates/core/, crates/crypto/, crates/storage/, crates/recovery/, crates/gui/, tests/ | Implementação futura por donos (005–010), fora desta ordem |

## 11. Referências, evidência e limitações

As referências técnicas foram consultadas em 09/12/2026; documentação de versão publicada, não teste local. Candidatos não são aprovações. URLs abaixo permitem revisão independente.

| Ref | Fonte e versão | Evidência utilizada |
|---|---|---|
| R1 | Rust Blog, Rust 1.85.0 / edition 2024 (20/02/2025): https://blog.rust-lang.org/2025/02/20/Rust-1.85.0/ | Estabilização de Rust 2024. |
| R2 | Rust Edition Guide 2024, Cargo resolver: https://doc.rust-lang.org/edition-guide/rust-2024/cargo-resolver.html ; Cargo Book (documentação online): https://doc.rust-lang.org/cargo/reference/resolver.html | Resolver 3 e resolução considerando rust-version; lockfile. |
| R3 | Rust Blog 1.100.1 (27/11/2026): https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/ ; lista de releases: https://blog.rust-lang.org/releases/ | Versão pontual publicada, candidata a pin. |
| R4 | Iced 0.14.0, manifesto publicado: https://docs.rs/crate/iced/0.14.0/source/Cargo.toml | Edição 2024 e rust-version 1.88 declarados; não garante MSRV do conjunto. |
| R5 | Rustc Book, Windows MSVC (documentação online): https://doc.rust-lang.org/stable/rustc/platform-support/windows-msvc.html | Targets suportados e requisitos do host. |
| R6 | Cargo Book, cargo vendor e cargo check (documentação online): https://doc.rust-lang.org/cargo/commands/cargo-vendor.html ; https://doc.rust-lang.org/stable/cargo/commands/cargo-check.html | Vendorização de fontes e opções locked/offline. |
| R7 | Microsoft Learn, Win32 LockFileEx (API Win32, sem pin de SDK nesta fase): https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-lockfileex | Primitiva candidata de lock, não prova do layout escolhido. |
| R8 | Microsoft Learn, Win32 WM_WTSSESSION_CHANGE (API Win32): https://learn.microsoft.com/en-us/windows/win32/termserv/wm-wtssession-change | Notificações de sessão candidatas. |
| R9 | Microsoft Learn, Win32 PBT_APMSUSPEND (API Win32): https://learn.microsoft.com/en-us/windows/win32/power/pbt-apmsuspend | Notificação de suspensão candidata. |
| R10 | Apache Software Foundation, Apache License 2.0 (jan/2004): https://www.apache.org/licenses/LICENSE-2.0 ; https://www.apache.org/licenses/LICENSE-2.0.txt | Texto da licença, incluindo patentes e redistribuição. |
| R11 | Open Source Initiative, MIT License (sem número de versão): https://opensource.org/license/mit | Termos permissivos e aviso obrigatório. |

Limitações: não foram acessados resultados de execução dos chats 02/03; não há árvore de dependências instalada, target Windows homologado, artefato executável funcional, schema físico, KDF/stack aprovados ou benchmark. Leitura documental e inspeção do ZIP/manifests são as únicas evidências locais. Não foi feita auditoria de segurança ou revisão jurídica completa. Metas de latência, política de lock/retention, licença e dependências permanecem propostas. Os testes indicados na seção 7 e comandos na seção 3 são futuros. A entrega está restrita à especificação; não há autorização de implementação.

**Fim de MA-FND-001-R01 — especificação entregue — aguardando revisão.**
