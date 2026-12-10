# MY ANOTHER — MA-FND-004 — CORE REVIEW R01

| Campo | Registro |
|---|---|
| Emissor da ordem | 00 — General Direction |
| Departamento | 01 — Core & Architecture |
| Revisão | R01, 09/12/2026 |
| Baseline | V0.0.1 Conception → V0.1.0 Foundation |
| Estado | Revisão integrada entregue — aguardando decisão da Direção |
| Parecer | Favorável à arquitetura; aprovação dos contratos condicionada a correções |
| Autoridade | Homologação exclusiva de 00, com aprovação de Koda |

## 0. Objeto, evidência e limites

Revisão cruzada das três entregas, e não uma quarta especificação independente. Base oficial: README, AGENTS, manifests e docs do pacote My-Another-MA-FND-001-003-R01.zip, SHA-256 718fb21ee639ee100c988d0243f89cbab4f01198f393920c038c8ae98741a05b, já analisados na MA-FND-001. Documentos R01 recuperados em suas versões persistidas:

| Documento | Linhas | SHA-256 |
|---|---:|---|
| MA-FND-001-R01-ARCHITECTURE.md | 513 | 83323be313b1722de495ad2f66cbf2a013a55a56abcb0ba9ae5606aad298c698 |
| MA-FND-002-R01-SECURITY.md | 409 | c3f04824dc331e00c785edf69e45630f764ec865d88a0da63b0292218654915d |
| MA-FND-003-R01-GUI.md | 591 | 06a13b765cee0c92619b8f2475303e0ee1da7c33de85d8375be0d19e08da807f |

As referências abaixo usam A=001, S=002, G=003, B=baseline; números são seções ou IDs locais de proposta. A revisão é documental: nenhuma dependência instalada, documento oficial alterado, código escrito, build/teste executado ou garantia de segurança demonstrada. Os cálculos de contraste relatados em G são evidência documental daquela entrega, não meus testes. Versões e fontes técnicas citadas pelos departamentos são candidatas; releases e compatibilidade real precisam de validação posterior. IDs IR-xx deste parecer não são novas decisões MA-DEC nem autorização de execução.

## 1. Pontos compatíveis

### 1.1 Decisões conceituais

| MA-DEC | Resultado | Observação |
|---|---|---|
| 001 | Compatível | Cofre independente e workspaces internos, sem pretender isolamento criptográfico entre workspaces. |
| 002 | Compatível | Windows exclusivo; Win11 x64 é candidato, não suporte já homologado. |
| 003 | Compatível | Senha individual, sem conta ou segredo global obrigatório. |
| 004 | Compatível | SQLCipher candidato satisfaz conceito de banco criptografado por cofre; prova do codec é gate. |
| 005 | Compatível no objetivo | Backup manual/auto, histórico, verificação, recuperação e restauração; forma de entrega de R exige correção. |
| 006 | Compatível | Open Source mantido; Apache-2.0 recomendada, revisão transitiva pendente. |
| 007 | Compatível | Adaptive, modo claro/escuro/auto, destaque e acessibilidade são coerentes; tokens não homologados. |
| 008 | Compatível com ressalvas | Sem notas, agenda, finanças ou dashboard funcional. Gestão ampliada de credenciais/clonagem precisa delimitação. |
| 009 | Compatível | Seis membros Cargo, monólito modular e executável único. |

### 1.2 Fronteiras propostas

A §2, S §7 e G §7.1 convergem exatamente quanto às dependências permitidas. Nenhum ciclo proposto.

| Crate | Depende diretamente de | Dono |
|---|---|---|
| ma-core | Nenhum crate interno | 01 |
| ma-crypto | Nenhum crate interno | 02 |
| ma-storage | core, crypto | 02 |
| ma-recovery | core, storage, crypto | 02 |
| ma-gui | core | 03 |
| my-another (app) | core, gui, storage, recovery; crypto apenas se imprescindível à composição | 01 |

A ordem de construção é core/crypto → storage/gui → recovery → app. Dependências externas por responsabilidade, nunca Iced/SQL/Win32 concreto no domínio. Não criar crate application ou protocol extra para IPC inexistente. Gates: cargo metadata/tree, core testável sozinho sem Iced e driver SQL, app único responsável pela composição. A separação em crates não é sandbox nem impede leitura de memória pelo processo comprometido.

### 1.3 Convergências funcionais

- A §5/6, S §5.4/7 e G §5/7.2/8: um cofre aberto por vez, epoch, IDs de operação, barreira visual imediatamente fechada, confirmação real de descarte e fechamento, bloqueio prioritário; nenhuma retomada automática após suspensão.
- S §5/6: journal rollback inicialmente, NTFS local, snapshot cifrado consistente, verificação integral, staging e preservação do original. A exige commit real; G nunca apresenta sucesso prematuro.
- A §4, S §5.1 e G WF-01/03/05: nome interno privado, identidade não derivada de caminho, seleção por ID, global sem conteúdo interno.
- A §5.4, S §6.2 e G WF-09: backup automático apenas quando elegível, sem desbloqueio automático, histórico protegido; 24h e 7/4/3 candidatos, não garantia de RPO.
- A §3/8, S §3 e G §7/10: MSVC, versão pinada, lockfile, inventário de código C, ativos e dependências; execução final sem rede.
- G §6 propõe contraste medido, moldura nativa, controles acessíveis, sem hardcode visual no domínio. A valida formato e política; GUI resolve tokens.

## 2. Incompatibilidades e divergências

Classificação: B = bloqueador de contrato antes de codificar a parte afetada; A = alta prioridade para definição; M = ajuste de escopo/UX. Não confundir divergência de proposta com violação de decisão oficial.

| ID / gravidade | Evidência cruzada | Divergência e impacto |
|---|---|---|
| IR-01 B | A §5.4; S §4.2–4.3/7; G WF-02, §5.1/8 | A proíbe emitir chaves à GUI; S/G requerem apresentação única de R e reentrada. Não confundir R com K-db/RK, mas R permite recuperar acesso e é credencial de alto valor. Exceção não autorizada; exportação protegida é alternativa ainda não validada. Sem contrato não há criação/recuperação completas. |
| IR-02 B | S §4.3; A §§5.4/6; G WF-02 | S confirma guarda antes de publicar; G mostra estágio de criação seguido da guarda; A admite cofre publicado com recuperação pendente. Risco de perder R após crash e dizer que recuperação está pronta. |
| IR-03 B | A §3.1; S §3.1; G §7 | Iced 0.14.0 declara MSRV 1.88; rusqlite 0.43.0 declara 1.89 segundo S. MSRV integrado não pode ser 1.88 com ambos. libsqlite3-sys 0.40.0 e features precisam confirmar pareamento real. |
| IR-04 B | A §2.3/5.1; S §5.2/7; G §7.2 | Autoridade Core, worker 02 e Task Iced convergem, mas falta dono único da fila e mecanismo de revogação que não dependa de worker bloqueado em KDF/I/O. Abortar Task não cancela SQL nem prova rollback. |
| IR-05 B | S §5.3; A §5.2; G §5/8 | Banco e active.meta não compartilham transação SQLite. Publicação, recuperação, idempotência e confirmação de durabilidade precisam protocolo fechado, inclusive falha de flush/replace e crash na confirmação. |
| IR-06 A | A §4.1/§5.2; S §5.1/7; G §8 | Revisão esperada é obrigatória em A para mutações disputáveis, opcional em S. Revisão do cabeçalho, schema, snapshot persistido, epoch e geração visual não podem ser o mesmo contador. |
| IR-07 A | A §6.4; S §4.3/5.2; G WF-06 | S admite liberar lease no lock, em outra seção recomenda manter enquanto aberto. A propõe retenção: sem definição é possível identificar cofre errado após troca de diretório. |
| IR-08 A | A §5.2/6; S §4.3; G diagrama §3/WF-02 | A permite criar e já retornar sessão, G encaminha ao desbloqueio, S não define sessão final inequívoca. Após recuperar senha, todas favorecem novo unlock; harmonizar com criação e troca de credenciais. |
| IR-09 B | S §6.3/7; A §4.1/5.4; G WF-10 | S recomenda nova RK/credenciais na restauração e admite substituição/clone; G não oferece substituição inicial; A admite mesmo ID em outro local. Cópias com mesma linhagem divergente podem parecer cofres independentes. |
| IR-10 A | A §4.3; S §5.1; G WF-01 | A prefere sem histórico por padrão; G lista referências/aliases neutros; S índice opt-in. Escolher consentimento e política de ID não autenticado. |
| IR-11 M | A §4.2; G WF-05; S §5.1 | A exige 1 workspace inicial e exclusão segura opcional; G prevê lista vazia válida e não oferece excluir. Semântica de vazio e escopo precisam alinhar. |
| IR-12 A | A §5.4; S §6.1–6.2; G WF-09 | A usa último backup bem-sucedido genericamente, S último automático verificado. G distingue criado/verificado; S publica somente depois de verificação. Definir status e relógio, evitar retenção baseada em catálogo não confiável. |
| IR-13 A | A §5.6; S §5.4; G §9 | Códigos diferentes para credencial/header, integridade, armazenamento, lock e commit incerto; UX pode criar oráculo ou retry inseguro se mapear genericamente. |
| IR-14 A | S §4.3/9; G WF-08; A §5.4 | Rotação RK real, rewrap de senha, regeneração R e migração são distintos. A Foundation não deve ganhar botão de rotação complexo sem protocolo e decisão; não pode prometer revogar backups históricos. |
| IR-15 B | S §4.4; A §5.4; G §5.1/7 | Tipos de segredo opacos no crypto, GUI depende só de core e widget Iced usa texto/callbacks. Definir caminho de ingresso sem dependência core→crypto nem conversão genérica de segredos em DTO; auditar clones, FFI, UIA e clipboard. |
| IR-16 A | G §6.2; A §4.2 | A sugere fallback de cor inválida; G preserva última válida e pede consentimento. Confundir cor inválida recebida com configuração antiga corrompida gera sobrescrita silenciosa. |
| IR-17 B | S §5.1/6.1; A §5.2; G WF-03 | Cofre diretório .myanother, não arquivo único, backup arquivo separado. Seletores, locator, locks físicos e staging precisam contrato de identidade/volume e limites. |
| IR-18 A | S §5.2/6.1; A §2.3; G §7.2 | Snapshot frio pode fechar conexão e reabri-la durante backup. Lock prioritário deve impedir reabertura depois de revogar sessão; MAC/verificação ainda precisam material sensível e finalização explícita. |
| IR-19 A | S §3.2; A §7; G §12 | Benchmarks têm hardware, repetições e metas diferentes. Não são resultados; consolidar gates e distinguir latência visual de tempo de concluir I/O. |
| IR-20 A | S §4.3/6.3; G WF-10/11 | Autenticação de backup/R não prova autorização de modificar cofre atual. Planejamento, confirmação e publicação devem vincular origem, alvo, credencial e prazo; não entregar sessão de leitura pelo fluxo R. |

## 3. Correções necessárias antes de aprovar contratos

### 3.1 Credenciais e publicação — IR-01/02/15/20

Decisão necessária da Direção: escolher mecanismo de guarda independente de R sem alterar MA-DEC-005. Recomendação técnica sob condição: distinguir EXPRESSAMENTE **credencial de recuperação de usuário** (R, 32 bytes CSPRNG, representação Base32 candidata) de chaves internas RK, K-db, KEK, K-header, K-backup, que jamais cruzam a GUI. Manter proibição geral de retorno de chaves. Se 00 autorizar exceção estrita para apresentação de R, esta será decisão registrada, não autorização presumida nesta revisão. S/G preferem essa solução por não introduzir mais uma senha de proteção; alternativa artefato de entrega cifrado com credencial independente atende proibição de GUI mas aumenta risco de perda/UX e requer prova de recuperação em outra máquina. Não exportar R em plaintext, nem clipboard automático. A entrada de R pelo usuário é credencial transitória, não retorno de chave do domínio.

Corrigir fluxo: PrepareCreate cria candidato cifrado em staging e material R; estado AwaitRecoveryAcknowledgment, nenhum cofre publicado nem sessão de leitura. Confirmar guarda por reentrada ou mecanismo equivalente aprovado; nunca persistir R em claro para retomar. Após confirmação, verificar e publicar; terminar em Locked, pedir senha. Cancelamento/lock/suspend antes de publicar revoga capacidade, limpa segredos, remove apenas staging inequivocamente próprio ou põe em quarentena cifrada; se commit incerto, preservar artefatos e reconciliar. Se crash depois de publicação, R já havia sido confirmada; não afirmar sucesso até verificar geração ativa. Não permitir criação regular sem recuperação provisionada. Se R perde-se após publicação mas senha válida, política explícita de regeneração após reautenticação; não exibir R anterior. Mesma disciplina para restore e regeneração.

Definir ingresso de SecretInput no core (tipo de transporte efêmero sem Debug/Clone/Serialize, armazenamento sensível e descartável); não pôr implementação criptográfica em core. Crypto 02 possui tipos internos independentes e recebe transferência controlada de ownership/borrow pela implementação storage/recovery. Não criar dependência gui→crypto. Evitar segundo pacote de abstrações; se precisar biblioteca de limpeza de memória no core, revisão conjunta de dependência pequena, não de engine. GUI envia comando sem registrar segredo; confirmação é comparada transitória e eliminada; auditoria de Iced TextInput, mensagens, IME e FFI antes da aprovação funcional. Fluxo RecoverAccess recebe R e nova senha em submissão única, preferível a guardar autorização de recuperação entre telas. Se necessário token opaco de curta duração vinculado a operação/identidade e revogável, sem acesso a workspace. Reautenticação da senha atual para alteração normal. Após alteração confirmada, invalidar sessão e estado Locked; em retry pedir credencial novamente.

### 3.2 Identidade, criação e restauração — IR-06/07/08/09/11/17

Adotar cofre-diretório .myanother e backup-arquivo .myanother-backup como candidatos de S; exigir confirmação pela Direção. Locator é capacidade de acesso a caminho escolhido e identidade física do diretório/volume, não VaultId. Probe só fornece descritor limitado não autenticado; AcquireLocked retém lease até Close, inclusive em Locked, e verifica identidade novamente antes de uso. Lease sem chave; nada de abrir outro destino antes de confirmar liberação. Diretório e arquivos componentes devem permanecer correlacionados por handle/IDs e não sofrer traversal. NTFS local inicialmente, sem UNC/reparse não permitidos; mídia removível apenas backup quando testada.

Criar exatamente um workspace Principal (nome localizado a ratificar); estado Empty em lista protegida só para filtro/consulta vazia ou se política mudar, não cofre recém-criado sem workspace; ausência total indica violação de invariantes. Recomendar adiar exclusão de workspace e exclusão física de cofre da Foundation, já que baseline não exige excluir. Se 00 optar por exclusão vazia, não último, revisão comparada e seleção substituta na mesma transação. Seleção persistida dentro do cofre.

Restaurar por padrão em nova pasta, nunca substituir original na primeira release. Em cenário sem original, preservar VaultId lógico/linhagem e gerar nova geração física e RK/credenciais (conforme S); se original ainda existe, recuperação separada explícita é uma cópia de mesma linhagem, não um novo cofre independente. Detectar conflito de ID autenticado entre referências conhecidas, exigir desregistrar referência antiga ou fluxo de abrir a cópia mediante aviso e exclusividade; não apagar original, não registrar ambas como independentes. Offline não há detecção universal de cópias em outros computadores. Clone com novo ID, remapeamento/autenticação e nova RK é tarefa futura, não requisito para recuperar conteúdo. Se 00 exigir cópias independentes na Foundation, incluir contrato de clone e testes explícitos. Substituição in-place adiada, pois restore em destino novo satisfaz recuperação completa sem perigo de overwrite. Restauração exige credencial do snapshot, senha nova e guarda nova R, verificação integral de candidato e publicação em destino vazio; terminar Locked. Não executar rotação/migração no original durante restore.

### 3.3 Worker e controle — IR-04/18/19

Adotar dois papéis lógicos: (1) coordenador de sessão/estado e admissão, pertencente a 01 e executado pelo app fora de espera bloqueante do worker; (2) worker único 02, thread-affine, dono de conexão/handles/chaves. Não criar um worker independente por crate recovery nem runtime SQL assíncrono apenas para encapsular rusqlite. Recovery executa na mesma trilha de exclusão, usando serviços restritos de storage/crypto. Quando um worker estiver bloqueado em chamada nativa, coordenador ainda recebe lock, revoga epoch e publica barreira; sinal cooperativo out-of-band, verificado antes/depois de cada estágio e no ponto de commit. Nenhuma promessa de interromper toda chamada FFI.

Uma operação sensível ativa, máximo candidato oito pedidos não secretos pendentes; nunca acumular senhas, pedidos conflitantes recebem Busy. Backup/verify/migração/restore/credenciais exclusivos em relação a storage ativo na primeira release. Preferências globais serializadas separadamente sem acesso ao cofre. Progresso coalescido em canal bounded; terminal e controle não podem ser perdidos por fila cheia; usar consulta de status/snapshot autoritativo para restabelecer consumidor. GUI Task espera resultado, não executa I/O síncrono nem controla rollback. Não empregar dois runtimes async sem necessidade comprovada. Se snapshot frio fechar DB, reabrir apenas se epoch continua ativo; caso revogado, concluir etapa irreversível/rollback, descartar buffers, sem reabertura para usuário.

### 3.4 Persistência e backup — IR-05/12/13/14

02 deve entregar especificação finita do formato V1 (encoding, limites, identidade, schema/profile), protocolo de publicação e tabela de falhas incluindo ReplaceFileW parcial e resultado desconhecido. Aprovar semântica antes de assinar portas; uso de SQLCipher/raw key, HMAC, journal DELETE/FULL, temp_store seguro e protocolo active.meta são candidatos coerentes, não prova de durabilidade. Nunca promover por maior timestamp, não apagar hot journal, não executar downgrade automático nem migrar banco ao tentar abrir. Testar fonte/destino no mesmo volume; backup antes de migração. Operação simples dentro de banco usa transação, troca de cabeçalho/geração usa protocolo específico. Preservar original e candidatos cifrados quando autoria/integridade incerta.

Backup automático contado desde último **automático verificado**, com antecipação explícita após troca de credenciais/migração conforme política; manual não reinicia agenda salvo decisão de 00. UTC para buckets 7 diários/4 semanas ISO/3 meses; preservar união e último válido, manual/pré-migração protegidos. Agendamento apenas desbloqueado e elegível; sem serviço Windows. Destino ausente/espaço insuficiente gera pendência, retry moderado candidato 15 min. Snapshot frio validado preferencial, não copiar DB ativo. Backup não é publicado como válido até verificação autenticada + integridade SQL/identidade e revalidação do destino. Verificação estrutural de arquivo externo não prova autenticidade. Histórico/catalogo só índice; poda autorizada por metadados autenticados, nunca por timestamps de FS. Falha de pós-publicação não alegar backup inexistente: marcar pendente de revalidação/resultado incerto sem contá-lo válido.

Trocar senha reencapsula mesma RK, não é revogação se adversário reteve cabeçalho antigo e mesma raiz; regenerar R também não altera snapshots históricos. Rotação de raiz real e fluxos de migração de codec complexos devem ser especificados, mas execução exposta ao usuário depende de escopo da Direção; não adiar mecanismo necessário à recuperação/riscos aprovados inadvertidamente. Sempre recomendar backup novo e alertar sobre credenciais históricas, sem reescrevê-las.

### 3.5 Compatibilidade tecnológica e manutenção

| Componente | Avaliação / gate |
|---|---|
| Rust 2024/resolver 3 | Compatível com baseline. Fixar toolchain candidata 1.100.1; projeto MSRV real ≥1.89 se rusqlite candidato mantido; 1.89 é piso documental, não garantia das transitivas. |
| Iced 0.14.0 | Candidato coerente com seleção de Rust; APIs Program/Task/Subscription favorecem fluxo. Renderer, UIA, DPI, tema e eventos Win32 precisam teste, não presumir suporte. |
| rusqlite 0.43.0 / libsqlite3-sys 0.40.0 | Candidatos de S §3.1; confirmar manifesto publicado e par de versões efetivamente resolvido. Driver síncrono no worker reduz dependências. SQLx não agrega valor imediato aqui. |
| SQLCipher Community 4.x | Compatível conceitualmente com MA-DEC-004; fixar release/profile efetivos, SQLite embarcado e OpenSSL 3.x suportado. Validar codec ativo, HMAC, keying e leitura por SQLite comum falhando. |
| RustCrypto Argon2id, XChaCha20-Poly1305, HKDF/HMAC, CSPRNG, zeroize | Papéis distintos, não criptografia redundante do banco; 02 decide releases, limites e AAD/canonicalização após parecer. Não implementar primitivas próprias. |
| Build nativo | MSVC/SDK/toolchain fixados; OpenSSL vendorizado pode exigir ferramentas C/Perl etc. Inventariar build e licenças, sem transferir pré-requisito de desenvolvimento ao usuário final. |
| Windows | Win11 x64 em release suportada, identificação exata; usar VM limpa e PC referência. Windows 10/ARM64/x86 não homologados inicialmente. |
| Licenças | Apache-2.0 recomendada, não aprovada. Revisar dependências transitivas/nativas, fontes e Lucide/Inter antes de distribuição; inventário único de terceiros com seção assets, não duas fontes divergentes. |

Gate de cadeia: confirmar um único libsqlite3-sys/provider compatível, sem features unificadas introduzindo SQLite comum, sem trace/load_extension, sem DLL inesperada no caminho de cofre. Cargo.lock, cargo metadata/tree -e features no target, hash e SBOM, pin do SDK, verificação do executável release em Windows sem rede e sem toolchain. Caso MSRV de transitivas supere 1.89, aumentar piso comprovado ou escolher combinação suportada; não ignorar rust-version. Para simplicidade, declarar MSRV inicial igual à toolchain pinada até provar matriz mínima. Sem fixar manifests nesta etapa. Reavaliar releases/advisories no momento de autorização, não promover versões apenas por aparecerem em documentos.

Fundamentação: A §11 R1–R11; S §11 R1–R15; G §15 R1–R9, consultados nas respectivas R01 em 09/12/2026. A presente revisão de compatibilidade usa essas evidências reportadas, não nova auditoria de APIs. Fontes centrais: https://doc.rust-lang.org/edition-guide/rust-2024/cargo-resolver.html ; https://docs.rs/crate/iced/0.14.0/source/Cargo.toml ; https://docs.rs/crate/rusqlite/latest/source/Cargo.toml.orig ; https://www.zetetic.net/sqlcipher/sqlcipher-api/ ; https://www.sqlite.org/atomiccommit.html ; https://www.rfc-editor.org/rfc/rfc9106.html . URLs dinâmicas não constituem pin de release. 

## 4. Decisões pendentes para 00

Agrupar IDs existentes em decisões integradas; não aprovar automaticamente. Prioridade B exige fechamento antes da parte de implementação que depende do contrato; A pode ser ratificada como política candidata com teste futuro explícito.

| ID | Mapeamento (A / S / G) | Recomendação consolidada | Prioridade |
|---|---|---|---|
| D01 | MA-A01/02; SEC-P01; GUI-P05 | Win11 x64 MSVC; Rust 1.100.1 candidato, 2024/3, MSRV integrado a provar; ZIP offline | A |
| D02 | MA-A08; SEC-P02; GUI-P12 | Apache-2.0 após análise; inventário/SBOM/nativos/assets | A |
| D03 | MA-A09; SEC-P03/04 | Suite S e perfil KDF candidato 64MiB/3/4, limites 64–256MiB, t3–10,p1–4; calibrar antes de release; mínimo 12 escalares Unicode, máximo 1024 bytes sem normalizar; validar por 02/03 | B |
| D04 | MA-A09; SEC-P05; GUI-P07 | Decidir mecanismo R e exceção visual (ou entrega cifrada); guarda antes de publicar, recuperação incompleta não sucesso | B |
| D05 | MA-A03/04; GUI-P10/11 | UUID aleatório tipado, nome NFC 1–80 escalares, limite bytes e casefold versionado; Principal; sem exclusão nesta release | A |
| D06 | MA-A05; SEC-P11; GUI-P02 | Catálogo opt-in com alias neutro explícito; sem histórico persistido por padrão, importar = registrar referência | A |
| D07 | MA-A07; SEC-P06/07; GUI-P01 | Diretório .myanother, backup arquivo distinto, lease até Close, uma instância por usuário/cofre ativo, NTFS | B |
| D08 | MA-A06/11; SEC-P08; GUI-P06/13/14 | Coordenador/worker, timeout 5s não reversão; inatividade 5min, suspensão/Windows lock/troca, sem desbloqueio automático | B |
| D09 | MA-A10; SEC-P09; GUI-P08 | Agenda 24h auto verificado/7-4-3, manual/pré-migração protegidos, só elegível desbloqueado | A |
| D10 | MA-A10; SEC-P10; GUI-P09 | Restore em pasta nova, nova RK/credenciais; linhagem explícita; sem clone/substituição in-place nesta release | B |
| D11 | MA-A11; SEC-P07/08; GUI-P13 | Reconciliar resultados e revisões; estados/erros padronizados; compare-and-set obrigatório para mutações disputáveis | B |
| D12 | MA-A12; SEC-P12; GUI-P03/04/05 | Adaptive, Auto/pt-BR/Midnight candidatos; gates UIA, DPI, latência e segurança; risco residual explícito | A |
| D13 | SEC-P05/10; GUI-P11 | Escopo de troca senha/regeneração R/rotação raiz e migração; diferenciar rewrap, revogação e recovery | B |
| D14 | SEC-P06/07 | Especificação bytes V1, limites (2GiB candidato), crash checkpoints, política de gerações e descarte | B |

## 5. Contratos recomendados (sem homologação)

### 5.1 Identificadores e autoridade

| Tipo semântico | Dono e finalidade |
|---|---|
| VaultId / WorkspaceId | Core, IDs aleatórios tipados; workspace vinculado a VaultId e nunca autorização isolada. |
| VaultLocator / Lease | Storage, identidade física e exclusividade; referência não autenticada até probe/auth. |
| SessionEpoch | Core, contador por processo não reutilizado, avança ao revogar/criar sessão; capacidade opaca vinculada a VaultId, epoch, lease. |
| OperationId | Core, único por vida do processo, retornado no aceite; GUI pode ter RequestId para correlação pré-aceite; nenhum ID é autenticação. |
| DomainRevision | Persistida e comparada na transação; revisão agregada inicial 0, checked increment só após mudança confirmada. |
| HeaderRevision / SchemaVersion / PhysicalGeneration / KeyGeneration | 02, independentes; troca senha não avança schema; publicação e restauração com geração explícita. |
| StateSequence | Core, ordem de snapshots/controle; distincta de revision persistida; GUI pode ter generation visual local. |
| RestorePlan / RecoveryAuthorization | Capacidade opaca, escopo, prazo, candidato, identidade de origem/alvo/revisão; revogável e uso único em confirmação. |

### 5.2 Operações e resultado

| Porta | Precondição | Pós-condição |
|---|---|---|
| ListPublic/Probe | Nenhuma sessão, locator permitido | Metadados técnicos mínimos não autenticados, sem nomes internos; não cria arquivo. |
| PrepareCreate/ConfirmCreate | Destino novo/lease, nome/credencial válidos | Candidato cifrado; guarda R confirmada antes de publicar; sucesso Locked, destino não sobrescrito. |
| Open/Unlock | Lease físico válido; senha P transitória | Open → Locked sem conteúdo; Unlock autentica AEAD/MAC/DB/ID/schema e emite sessão/snapshot. |
| ReadSnapshot/Workspace/Settings | Sessão corrente e, em mutação, expected revision | Dados mínimos; transação, vínculo, invariantes e nova revisão; conflito não sobrescreve. |
| GlobalSettings | Escopo público, revisão | Preferência válida persistida ou erro/preview temporária; não corrige dados desconhecidos silenciosamente. |
| Lock/Close/Switch | Pedido prioritário com alvo/generation, não bloqueado pela fila | Revogação imediata; Locked só após descarte e fechamento; Close libera lease; Switch abre novo apenas após NoVault confirmado. |
| CreateBackup/Verify/List | Sessão ou autorização específica de verificação | Escopo estrutural vs autenticado integral; snapshot cifrado, sem sucesso prematuro. |
| PlanRestore/ApplyRestore | Fonte verificada, destino vazio, confirmação e credenciais novas | Candidato validado, origem intacta; resultado confirmado Locked. Plano invalidado se identidade muda. |
| RecoverAccess/ChangePassword/RegenerateR | R ou reautenticação P conforme operação | Atualização autenticada atômica; novo unlock exigido; R guarda pré-publicação; histórico não reescrito. |
| Cancel/GetStatus/Reconcile | ID, escopo autorizado, sem segredo em consulta | Solicitação cooperativa e terminal real; consultar estado autenticado se commit incerto. |

Terminal mutuamente exclusivo: Confirmed, Rejected(sem mutação publicada confirmada), CancelledBeforeCommit, OutcomeUnknown. Conflict é Rejected com instrução de recarregar. Falha de transporte ou timeout não implica terminal. Progresso fase/contagem verificável, sinal cancellable; cancel accepted é somente solicitação. Uma vez admitido, operation_id possui terminal único enquanto processo vivo (estado retido até reconciliação/consumo por política limitada). Repetir mesmo ID não reexecuta; tentativa nova exige terminal conhecido. Repetição de lock/close que já atingiu estado é no-op; seleção/configuração idênticas podem ser no-op. Após crash, não prometer exactly-once: reconciliar identidade/geração/revisão por storage, IDs únicos/novos destinos para create/backup e não reexecutar commit incerto. Sem criar journal geral de mensagens persistentes sem necessidade; journal/intent de publicação específico de 02 é obrigatório para recuperação.

### 5.3 Ciclo de vida e falhas

| Estado | Barreira / autoridade | Transições |
|---|---|---|
| NoVault | Pública; sem lease | PrepareCreate, Open, PlanRestore |
| Creating / AwaitRecoveryAcknowledgment | Pública, somente fluxo secreto aprovado | Confirm → Locked; cancel pré-commit → NoVault; incerto → RecoveryRequired |
| Opening / Locked | Pública, lease retido e nenhuma chave/sessão de leitura em Locked | Unlock, Close, RecoverAccess |
| Unlocking | Pública, credencial consumida | Sucesso → Unlocked; rejeição → Locked; revogação → Locking; inconsistência → RecoveryRequired |
| Unlocked | Protegida apenas para epoch vigente | Mutações/backup; lock/close/switch revogam imediatamente |
| Locking | Oculta, capability revogada | Encerrar worker/segredos; Locked se confirmado; LockUnconfirmed se não |
| Closing / Switching | Oculta; não admite novo cofre | NoVault só com lease liberado; depois Open novo |
| LockUnconfirmed | Oculta, nenhuma autorização interna, lease conservado se possível | Retry de fechamento, encerramento controlado, RecoveryRequired se persistência incerta |
| RecoveryRequired | Oculta, sem mutação normal | Reconcile com autoridade/credencial específica; Locked/NoVault apenas com resultado confirmado |
| Restoring / Recovering | Pública, capacidade restrita | Cancel pré-commit; sucesso → Locked; incerto → RecoveryRequired |
| Terminating | Oculta, novos comandos recusados | Drenar/fechar; não depende de callback final para durabilidade |

Estado de operação é eixo separado Idle, Running, CancelRequested, CommitNonCancellable, Reconciling, Terminal. Não proliferar estados de lifecycle por tipo de I/O. GUI mantém barreira independente; nenhuma transição protegida motivada só por callback. Controle de revogação é prioritário, não descartado por navegação local; snapshot perdido deve ressincronizar sem mostrar versão antiga. Ao lock durante KDF, backup ou provisionamento R, invalidar epoch e ocultar tudo; terminar/abortar etapa segura sem entregar nova sessão. Prazo 5s de tentativa de drenagem candidato, não garantia; avisar espera/falha, nunca liberar sessão antiga. Shutdown de emergência é excepcional e sujeito a reconciliação no reinício, não fluxo de segurança normal. Suspensão pode ocorrer sem tempo de callback: no resume barreira fechada e reautenticação efetiva, limpar dados sob controle. Política de inatividade não depende de background ou relógio civil, nenhuma tarefa de fundo reinicia timer.

### 5.4 Erros consolidados

| Código público recomendado | Mapeia / ação |
|---|---|
| CredentialRejectedOrIntegrityUnknown | S CredentialOrHeaderInvalid; credencial/header não autenticado indistinguíveis; retry explícito, sem oráculo |
| IntegrityFailed | Integridade verificável falhou; preservar, recuperação autorizada |
| UnsupportedFormat / UnsupportedEngine / MigrationRequired | Capacidade/versão; sem fallback nem migração implícita |
| ValidationFailed / Conflict / NotFound | Campo/revisão/referência; corrigir/recarregar sem segredo |
| Busy / LeaseUnavailable | Recurso ocupado; não forçar lock |
| AccessDenied / StorageFull / DestinationUnavailable / IoFailure | Problema de I/O com efeito conhecido; orientar ação segura |
| OutcomeUnknown / RecoveryRequired | Commit incerto, bloquear mutações, reconciliar |
| CancelledBeforeCommit | Cancelamento confirmado, não confundir com pedido |
| LockUnconfirmed / CloseUnconfirmed | UI oculta, recursos não confirmados; retry controlado ou shutdown |
| BackupNotVerified / BackupVerificationFailed | Não contar como cópia válida; preservar histórico |
| InternalFailure | Falha inesperada sanitizada, fail closed |

Erro contém categoria, operation ID, ação segura e condição de retry, não erro bruto de SQL/crypto/SO. Sem segredo, caminho completo, nome interno, dumps. Nunca transformar I/O em erro de senha. Status público e revisão de controle separados de snapshot protegido. Alias persistido apenas consentido, nomes privados desbloqueados. Para cor inválida solicitada, rejeitar preservando última válida; fallback temporário com aviso quando leitura antiga corrompida/unsupported, não overwrite.

### 5.5 Respostas diretas ao departamento 02 (S §12)

1. **Sessão e lease:** um cofre aberto por processo, lease até fechar inclusive Locked; epoch revogado imediatamente em lock/close/switch; operation_id correlaciona, não autoriza; ignorar payload stale e recuperar estado de controle por snapshot.
2. **Segredo, worker e idempotência:** transferência única SecretInput pela porta, secret wrappers privados 02, worker thread-affine único, coordenador fora da espera bloqueante, timeout 5s apenas aviso; consultar terminal, não repetir após OutcomeUnknown. Tipos §5.4. R exige decisão D04.
3. **Domínio e estado:** IDs tipados, revisão obrigatória em mutações disputáveis, workspace inicial e seleção interna; versões separadas §5.1; catálogo opt-in; falha de lock/commit mantém barreira sem capacidade ativa, estados explicitados §5.3.
4. **Restore e clone:** adiar clone e substituição in-place; restaurar nova pasta como mesma linhagem, nova RK/credenciais e aviso de conflito; nunca apagar origem. 00 decide; 02 propõe retenção de gerações e protocolo, core exige confirmação/autorização. Não prometer deduplicar todos os computadores.
5. **Stack:** Win11 x64 MSVC, toolchain pinada 1.100.1 candidata, MSRV não menor que 1.89 para combinação documentada; release offline com gates codec/features/ABI e auditoria conjunta; Apache-2.0 proposta. Ver §3.5.

### 5.6 Respostas às questões de 03 (G §14)

1. Três eixos aceitos; lifecycle do core, barreira da GUI e estado de operação separados; controle prioritário, confirmações após fechamento efetivo.
2. IDs/revisões §5.1, terminal/reconciliação §5.2; perda de evento não autoriza replay da mutação.
3. Janela única, instância por usuário/lease físico; catálogo inicial vazio por padrão ou opt-in; importar só referência.
4. Workspace Principal, seleção persistida, exclusão adiada; tema global em LocalAppData candidato, preferências internas cifradas; validação de contraste pela GUI.
5. Worker único, canal de controle independente, cancel cooperativo; app integra eventos WTS/suspend/resume/exit; GUI mascara imediatamente, não faz SQL.
6. Iced/Windows compatíveis como candidatos; gate UIA/renderer/clipboard, código de segurança não depende da GUI. Revisão de stack/feature/licença conjunta.

## 6. Riscos identificados e validação integrada

| Risco | Gate de aceite futuro / mapeamento |
|---|---|
| R perdida antes da guarda ou material secreto na GUI | D04, crash antes/depois de confirmação, fixture R inválida/válida, canários incluindo UIA/clipboard/artefatos; A I11/U12, S S03/S07/S11/S19, G T16/T29 |
| Falso lock durante commit, FFI ou KDF | Simular lock durante cada fase, fila cheia, suspensão e retorno atrasado; zero payload stale, janela neutra na próxima renderização, confirmação real de recursos; A U06–10/I09/W04, S S16, G T13–20 |
| Commit incerto e callback perdido | Falha em cada checkpoint de active.meta e transação (≥10 repetições por ponto conforme S); anterior ou nova consistente ou RecoveryRequired explícito; sem sobrescrita, sem retry cego; A I02/I08/U08, S S07–10/S17, G T14/T15 |
| Cópia de cofre conflitante / alias físico | Duas contas/instâncias, handles, junctions, hardlinks, rename, mesma linhagem; um writer cooperante, origem preservada, sem traversal; A W05/W07, S S15/S18, G T03/T23 |
| Backup inválido, retenção e credenciais históricas | Reabertura/restauração em Windows offline diferente; auth + SQL + invariantes; mídia removida, poda segura, regressão relógio, senha histórica; A I05–07/W10, S S12–14/S21, G T21–24 |
| Build com SQLite sem codec/dll indevida | Pin e árvore de features, gates de codec/HMAC e perfil, SQLite comum não lê fixture, VM limpa sem runtime dev, licenças/SBOM; A W01/W02/W09, S S01/S22, G T26/T28 |
| Latência e memória excessiva | PC referência e VM definidos, 5 aquecimentos/30 repetições de S; p95 de resposta visual ≤100ms em 100 interações, lock visual mesma meta após evento recebido; KDF 250–750ms e unlock p95≤2s/100MiB candidatos; nunca reduzir segurança para atingir tempo; A W03, S §3.2, G T12/T17 |
| Invariantes e privacidade | Nome Unicode/casefold, ID/revisão/conflitos, workspace inicial, preferência inválida, catálogo opt-in, zero vazamentos em telas/logs/canários; A U01–05/U11–14, S S02/S06/S11, G T01/T05/T25/T27/T30 |
| Acessibilidade/tema | G T06–11: teclado, Narrador/Inspect, DPI 100/125/150/200%, alto contraste, fallback, Auto responde ≤1s candidato; sem alegar WCAG certificada |
| Rollback legítimo antigo, malware, exclusão externa | S T01–12/S20: reconhecer limite, não prometer detectar todo rollback ou impedir SO hostil; documentar risco aceito e defesa adicional |
| Escopo/complexidade | Não adicionar VFS customizada, SQLx/runtime extra, WAL, clone, múltiplos cofres abertos, exclusão física ou IPC no Foundation sem justificativa/decisão |
| Licença e supply chain | Confirmar artefatos nativos/ativos por versão e hash, revisar advisories atuais quando autorizado, nenhuma publicação sem decisão de licença |

As matrizes A §7 (U/I/W), S §8 (S01–22) e G §12 (GUI-T01–30) permanecem cumulativas. Agrupar cenários equivalentes em VAL-IDs da Direção sem excluir cobertura e registrar todos os IDs de origem. Fuzz/parser, canários, memória, perfis de KDF e falha de energia são evidência separada; teste de strings não prova ausência universal de plaintext; kill de processo não simula toda falha elétrica. Critério de bloqueio: qualquer falha de integridade, isolamento, recuperação, commit, segredos, controle real de sessão ou acessibilidade essencial impede futura homologação. Esta seção é plano de testes, nenhum PASS executado na revisão.

## 7. Parecer técnico final

**Favorável à preservação do monólito modular e das fronteiras dos seis membros; desfavorável à homologação incondicional dos contratos R01 como se fossem definitivos.** Não há incompatibilidade estrutural que exija refazer o projeto. O risco principal concentra-se em credenciais/guarda, protocolo multi-arquivo, identificação de restauração e integração entre sessão e execução. São pontos corrigíveis no desenho, sem expansão de escopo.

Recomendação de sequência para a Direção:

1. Aprovar ou revisar D01–D14, especialmente D03/D04/D07/D08/D10/D11/D13/D14. Fixar política de recuperação explícita sem chaves internas na GUI.
2. Solicitar a 02 a minuta revisada da especificação de formato/protocolo, credenciais e crash points; a 03 a revisão dos wireframes WF-02/03/05/06/10/11 e mensagens; a 01 a consolidação semântica deste relatório. Não pedir a cada departamento para alterar contratos oficiais isoladamente.
3. Depois de revisão conjunta e aprovação de Koda, 00 integra docs/ARCHITECTURE.md, CONTRACTS.md, DECISIONS.md, TASKS.md, SECURITY.md, STORAGE_FORMAT.md, THREAT_MODEL.md, RECOVERY.md, DESIGN_SYSTEM.md, PRODUCT.md e VALIDATION.md; README/CHANGELOG conforme estado real. Nenhum desses arquivos foi modificado aqui.
4. MA-FND-005 a 010 permanecem bloqueadas até autorização específica. Quando autorizada, implementação em incrementos pequenos: domínio/coordenador e fakes; storage/crypto e fault injection; recovery; GUI sobre contratos; integração Windows e homologação. Não instalar dependências ou alterar manifests nesta revisão.
5. Aprovação de arquitetura não equivale a certificação criptográfica ou autorização de uso real. Validar versões/licenças, funcionamento offline e testes integrados antes de release.

**Handoff 00:** as três especificações são compatíveis nas decisões conceituais. Resolver os 14 grupos de decisão; 20 incompatibilidades/divergências rastreadas, com correções propostas e respostas às cinco perguntas de 02 e seis de 03. Recomenda-se condicionar a aceitação final às correções B, sem paralisar decisões conceituais que já convergem. Homologação exclusiva da Direção Geral.

**Estado:** revisão integrada entregue — aguardando decisão da Direção.
