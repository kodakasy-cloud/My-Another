# My Another — MA-FND-002-R01 | Cryptography & Storage

| Campo | Registro |
|---|---|
| Revisão | R01 — 09/12/2026 |
| Departamento | 02 — Cryptography & Storage |
| Emissor da ordem | 00 — General Direction; autorização de Koda |
| Baseline | V0.0.1 Conception; alvo V0.1.0 Foundation |
| Estado | **especificação entregue — aguardando revisão** |
| Natureza | Proposta técnica para MA-FND-004; não homologada |
| Escopo de responsabilidade | crates/crypto, crates/storage, crates/recovery |

## 1. Resumo executivo e controle de escopo

Recomenda-se, para validação futura, SQLCipher Community 4.x via rusqlite, compilado com provedor criptográfico empacotado, um banco independente por cofre e uma chave raiz aleatória de 256 bits por cofre. Argon2id deriva uma chave de proteção da senha; uma credencial de recuperação aleatória independente permite recuperar a mesma chave raiz. Envelopes autenticados protegem a chave raiz, e subchaves com finalidades distintas protegem banco, cabeçalho e manifesto de backup. Trocar senha não exige recriptografar o banco; revogar uma chave comprometida exige rotação real e tratamento dos backups históricos.

Preferir persistência transacional, armazenamento local NTFS como alvo inicial, bloqueio exclusivo do cofre, journal de rollback na Foundation e snapshots consistentes que nunca passem por banco em texto puro. Backups devem ser restauráveis offline, verificados antes da publicação e antes de substituir dados existentes. O desenho proposto não promete resistência contra invasor com controle do Windows/processo desbloqueado, rollback admissível ou destruição externa.

**Autorizado:** especificação. **Não autorizado:** código funcional, instalação/atualização de dependências, alterações de manifests e contratos oficiais, publicação, execução de outras tarefas. Nenhum desses atos ocorreu. Não se deve usar dados reais antes da homologação.

### 1.1 Baseline documental efetivamente lida

Pacote mais recente localizado: My-Another-MA-FND-001-003-R01.zip (09/12/2026); SHA-256 do ZIP lido: `718fb21ee639ee100c988d0243f89cbab4f01198f393920c038c8ae98741a05b`. Foram lidos README.md, AGENTS.md, SECURITY.md da raiz, todos os 11 documentos de docs/ e os prompts dos departamentos 01/03; a ordem MA-FND-002 anexada foi lida diretamente. O esqueleto não é um aplicativo funcional. A ordem atual autoriza somente especificação e supera qualquer espera anterior.

| Decisão aprovada | Preservação nesta proposta |
|---|---|
| MA-DEC-001 | Cofres independentes; workspace é organização interna, não segunda fronteira criptográfica. |
| MA-DEC-002 | Windows exclusivo; versões/arquiteturas ainda pendentes. |
| MA-DEC-003 | Senha individual de cada cofre; sem senha global obrigatória. |
| MA-DEC-004 | Banco criptografado independente por cofre. |
| MA-DEC-005 | Backup manual/automático, histórico, verificação, restauração e recuperação independente offline. |
| MA-DEC-006 | Open Source; licença específica e transitivas pendentes. |
| MA-DEC-007 | Adaptive pertence a 03; não afetado. |
| MA-DEC-008 | Foundation inclui somente ciclo de vida, workspaces, configurações e recuperação. |
| MA-DEC-009 | Monólito modular Cargo Workspace; sem ciclos de dependência. |

Sem conta online, servidor, sincronização, telemetria ou plugins externos. Sem implementação de notas, agenda ou finanças. As respostas dos outros chats não estão presumidas; os contratos abaixo são ofertas sem homologação.

## 2. Modelo de ameaças

**Ativos:** dados e nomes de workspaces, credenciais, chaves, snapshots, configurações internas, disponibilidade e integridade. **Fronteiras:** disco/backup → leitor de formato não confiável → crypto/storage/recovery; UI → Core → operações autorizadas → conexão; Windows e hardware integram a base de confiança. Crates não isolam memória de um mesmo processo. Adversários considerados incluem quem copia arquivos sem credencial, quem os altera, outro processo local e falhas acidentais.

| ID | Ameaça | Objetivo/mitigação proposta | Limite residual |
|---|---|---|---|
| T01 | Furto de cofre ou backup fechado | Banco autenticado, raiz aleatória, envelopes, nenhuma credencial persistida em claro | Tamanho, existência e datas podem vazar; senha fraca é recuperável por tentativa. |
| T02 | Tentativas offline de senha | Argon2id calibrado, salt individual, senha forte; limites de parâmetros | Atraso na GUI não limita um atacante que dispõe da cópia. |
| T03 | Adulteração de páginas, cabeçalho, manifestos ou mistura de cofres | HMAC de páginas, AEAD e MAC de cabeçalho, ID interno e identidade de geração, verificação explícita | Não provar histórico/frescor; substituição por snapshot antigo íntegro pode passar. |
| T04 | Corrupção, disco cheio, crash e falta de energia | Transações, sincronização, staging, checkpoints e cópias verificadas | Firmware/SO/disco podem violar garantias de flush; recuperação depende de cópia disponível. |
| T05 | Perda, roubo, ransomware ou exclusão do disco | Backups históricos em destino físico independente, cópia desconectada | Não impedir apagamento/criptografia externa; cópia no mesmo disco não basta. |
| T06 | Malware, administrador hostil, depurador ou leitura de processo | Minimizar vida de chaves e buffers, reduzir dumps e exposição, bloquear sessão | Se Windows/processo estiver comprometido, não há garantia de confidencialidade. |
| T07 | Acesso ao PC durante cofre aberto, captura de tela/clipboard | Bloqueio por inatividade, suspensão/troca e limpeza de UI | Não desfaz captura prévia, keylogger ou histórico do clipboard. |
| T08 | Vazamento por log, WAL, journal, temp, migration, dump | Temp em memória, páginas criptografadas, logs por códigos seguros, staging criptografado | Metadados de SO, paginação, hibernação, restos em SSD podem persistir. |
| T09 | Roubo de senha/chave de recuperação, inclusive antigas | Credenciais independentes, rotação e aviso explícito sobre backups | Segredos copiados e snapshots históricos não podem ser revogados remotamente. |
| T10 | Arquivos de entrada malformados, truncados ou enormes; reparse points, concorrência | Parser delimitado antes do KDF, caminhos internos fixos, locking por identidade física, limites de I/O | Não defender contra administrador capaz de manipular o processo/sistema. |
| T11 | Dependência vulnerável, DLL indevida ou build sem codec | Lockfile, SBOM, auditoria de advisories, prova de codec no executável, fail closed | Não constitui auditoria externa ou certificação. |
| T12 | Replay de páginas ou geração anterior autenticada | Vínculo de IDs, checagem de manifesto, revisão monotônica local para avisos | Sem âncora externa confiável, rollback total é indistinguível de restauro legítimo. |

Prioridade de gate: T01–T04, T08–T11. Tratar confidencialidade em repouso, integridade autenticada e recuperação separadamente. Não usar ACL, BitLocker ou ocultação de extensão como substituto da criptografia do cofre; BitLocker e ACL são defesas adicionais úteis. DPAPI não deve ser requisito para abrir backup em outro Windows. Não prometer exclusão segura em SSD ou apagamento de todas as cópias.

## 3. Opções de armazenamento e recomendação

| Alternativa | Proteção e adequação | Windows, manutenção e distribuição | Avaliação |
|---|---|---|---|
| SQLCipher Community 4.x + rusqlite | Criptografia transparente de páginas com AES-256-CBC e HMAC-SHA512 na configuração padrão 4.x; suporte a chave binária; SQL e transações mantidos; journal/WAL com páginas cifradas, temporários exigem configuração [R1–R2]. | Fork ligado à versão SQLite; acompanhar correções de ambos. Community BSD-3-Clause; rusqlite MIT. Build C e OpenSSL nativos, integração com MSVC. | **Preferido**; somente após validar build, codec, licença e backup. |
| SQLCipher Community pré-compilado/link externo | Mesmos objetivos criptográficos, se build correto | Flexibiliza atualização do provedor, mas exige ABI, origem/verificação da DLL, caminho seguro de carga e redistribuição. Sem depender de instalação manual do usuário. | Reserva se vendoring não for viável; não usar DLL SQLite genérica. |
| SQLite3MultipleCiphers | Oferece perfis de cifra, requer seleção/versionamento e verificação de autenticação, journals e migração [R6]. | MIT no projeto; licenças de componentes adicionais e manutenção da versão SQLite devem ser auditadas. Link e integração Rust/Windows precisam de prova. | Alternativa de contingência, não afirmar equivalência entre perfis. |
| SQLite normal + criptografia por coluna/registro | Campos selecionados cifrados, índices/esquema e temporários podem vazar; maior complexidade para consultas e migrações. | Integração simples, mas composição manual exige análise extensa; não satisfaz integralmente MA-DEC-004 sem proteção adicional. | Rejeitado para Foundation. |
| SQLite SEE | Extensão oficial comercial/licenciada; confirmar algoritmos, licenciamento e distribuição contratual. | Dependência proprietária dificulta distribuição/reprodução aberta e exige análise de acesso ao código. | Não preferida para Open Source. |
| SQLx com SQLite | Abstração assíncrona útil, mas não é prova de banco criptografado; requer integração explícita do codec e controle do link. | Mais runtime/abstrações para um único trabalhador local; risco de unificação de features da biblioteca C. | Avaliar futuramente; rusqlite síncrono em worker isolado é mais simples para este escopo. |

### 3.1 Stack candidata e avaliação de versões/licenças

| Peça | Candidato (referência documental, não pin aprovado) | Licença a revisar / finalidade |
|---|---|---|
| SQL | rusqlite 0.43.0 e libsqlite3-sys 0.40.0, documentados [R3–R4]; features candidatas bundled-sqlcipher-vendored-openssl e, se validado, backup | MIT; conferir grafo real de features, MSRV (rusqlite 0.43.0 declara 1.89), ABI e build. |
| Codec | SQLCipher Community série 4.x, release/SQLite embarcado exatos a medir via runtime e fontes do build | BSD-3-Clause, SQLite public domain (conferir avisos e componentes); sem depender de licença comercial/FIPS. |
| Provedor | OpenSSL 3.x suportado (ou versão suportada pela combinação escolhida), vendorizado; patch exato pendente | Apache-2.0 nas versões desde 3.0 [R7]; revisar openssl-sys/src e conteúdo redistribuído. |
| KDF | RustCrypto argon2 (0.5.3 consultada; 0.6.0 aparece no índice; avaliar API, advisories e MSRV antes de fixar) | MIT/Apache-2.0 [R8]; Argon2id conforme RFC 9106. |
| Envelopes | RustCrypto chacha20poly1305 0.10.1 consultada, XChaCha20-Poly1305 | MIT/Apache-2.0 [R9]; AEAD, nonces de 24 bytes. AES-256-GCM alternativa com disciplina explícita de nonces. |
| Separação | HKDF-SHA256, HMAC-SHA256 via bibliotecas consolidadas RustCrypto | RFC 5869 [R10]; releases e licenças exatas pendentes. |
| Aleatoriedade | getrandom ou API equivalente de CSPRNG do SO | Nunca PRNG de jogo ou timestamp; confirmar backend Windows e licença da release. |
| Memória | zeroize (1.9.2 observada [R11]), secrecy opcional | MIT/Apache-2.0 a conferir no release; não resolve todas as cópias. |
| IDs e formato | UUID aleatório ou ID binário de 128 bits CSPRNG; serializador limitado/canônico | Crates e licença pendentes, sem serialização genérica de segredos. |

Primeiro candidato: build x86_64-pc-windows-msvc; validar Windows 11 x64 em máquina do usuário e VM limpa, com versões mínimas a decidir em 004. Build C/C++ toolchain MSVC, SDK e pré-requisitos OpenSSL (avaliar Perl e utilitários exigidos pelo build escolhido); **runtime** deverá funcionar offline sem toolchain, Python, Perl, OpenSSL de sistema ou serviço. Usar binário local integrado quando possível; inventariar DLLs e runtime VC necessários. Travar resolução via Cargo.lock, SBOM inclusive código C vendorizado, revisar avisos, fontes, crates opcionais (não habilitar load_extension, trace nem features amplas desnecessárias), fontes/licenças de build e transitive dependencies. Revisar atualizações de SQLite, SQLCipher, OpenSSL e RustCrypto; sem distribuição antes de licença do produto e avisos aprovados pela Direção. Não assumir reproducibilidade bit a bit sem teste.

**Gate obrigatório do codec:** em build release, validar cipher_version, versão SQLite, provedor e opções efetivas, cifrar e reabrir fixture, SQLite comum deve falhar para leitura sem chave; abrir com chave errada deve falhar; verificar HMAC ativo, page size/profile e temp_store. Qualquer falta de codec, perfil inesperado ou configuração insegura impede criar/abrir, sem modo de fallback plaintext. Definir versão de formato SQLCipher persistida independente da versão de app.

### 3.2 Benchmark futuro (não realizado)

Fixtures sintéticas: 10 mil workspaces/registros auxiliares de teste, payloads fictícios de 1 KiB; bancos aproximados de 10/100/500 MiB gerados exclusivamente no harness (não criam módulos de produto). Comparar SQLCipher empacotado versus link externo e, se necessário, SQLite3MC; SQLite puro apenas como referência não elegível usando dados sintéticos. Máquina-alvo inicial i5-3470/16 GiB se disponível, mais Windows x64 limpo com 8 GiB; registrar CPU, RAM, SSD/HDD, build, codec e SO. 5 aquecimentos, 30 repetições em release; publicar p50/p95, pico de RAM, tamanhos, I/O, espaço temporário e resultados brutos.

| Métrica | Critério inicial proposto, sujeito a 004 |
|---|---|
| KDF senha | p95 250–750 ms no hardware-alvo, pico compatível com limite configurado; não reduzir abaixo do piso escolhido para atingir tempo. |
| Desbloqueio normal | p95 ≤ 2 s para 100 MiB sem varredura integral; UI responsiva durante KDF/I/O. |
| CRUD em transação (100 itens) | p95 ≤ 300 ms em SSD; medir separadamente HDD e piores casos. |
| Backup e verificação 100 MiB | p95 ≤ 20 s em SSD local; registrar taxas para HDD/USB; progresso cancelável antes da publicação. |
| Migração/rotação 500 MiB | Espaço máximo medido e pré-checagem; nenhum arquivo plaintext; sem promessa de limite de tempo até benchmark. |
| Empacotamento | Build repetível a partir de lockfile/artefatos registrados; executável funciona sem rede/SDK na VM limpa. |
| Segurança | Todos os gates T01–T11 relevantes atendidos; desempenho nunca permite desligar HMAC, trocar chave por senha direta ou remover durabilidade. |

Meta temporal é hipótese, não resultado. Se alvo não for atingido, rever hardware suportado, batch/worker e experiência; não enfraquecer criptografia sem revisão.

## 4. Chaves por cofre, credenciais e memória

### 4.1 Hierarquia proposta

```text
CSPRNG Windows → raiz aleatória RK (32 bytes), única por cofre/geração de chave
Senha UTF-8 + salt P (16 bytes) → Argon2id → KEK-P (32 bytes)
Recuperação aleatória R (32 bytes) + salt R (16 bytes) → HKDF → KEK-R (32 bytes)
KEK-P → AEAD envelope P(RK)
KEK-R → AEAD envelope R(RK)
RK → HKDF-SHA256 com contexto fixo e ID cofre / geração de chave
       ├── K-db (32 bytes) → SQLCipher raw key
       ├── K-header (32 bytes) → HMAC-SHA256 do cabeçalho completo
       └── K-backup (32 bytes) → HKDF com backup_id → MAC de manifesto e snapshot
```

RK permanece aleatória; não usar a senha nem a recuperação diretamente como chave de SQLCipher. Aplicar derivação com labels distintas versionadas, por exemplo MA/v1/db, MA/v1/header, MA/v1/backup; encoding de contexto canônico sem concatenação ambígua, salt/contexto normatizado na especificação de bytes futura. Banco cifrado uma vez pelo SQLCipher, sem dupla criptografia de todas as colunas. SQLCipher continua responsável por integridade das páginas e derivação interna de sua chave HMAC; no modo raw key não há segunda KDF de senha. Nunca desativar HMAC do codec. A API específica de passagem da chave binária e o caminho FFI devem ser revisados; evitar SQL textual contendo a chave e traços. Se API exigir representação hexadecimal no buffer de chamada, mantê-lo zeroizável e de vida mínima; jamais interpolar em logs ou mensagens.

Cada envelope usa XChaCha20-Poly1305 com nonce aleatório novo de 24 bytes gerado por CSPRNG inclusive na troca de senha/chave. AAD codifica versão, cofre, geração da raiz, tipo de slot, algoritmo, salt, parâmetros e revisão do slot. Não incluir campos mutáveis de outro slot na AAD para permitir troca independente; K-header autentica o conjunto completo e a identidade da geração ativa. Comparações de tags pela biblioteca, sem implementar comparação própria. Sem verificadores de senha separados: sucesso de AEAD + MAC de cabeçalho + validação de banco são pré-condições de abertura.

### 4.2 KDF e credenciais

RFC 9106 (Argon2id v=0x13 = 19, [R12]) recomenda perfil de memória alta e alternativa de memória restrita. Candidato inicial para Windows: m=65.536 KiB (64 MiB), t=3, p=4, saída 32 bytes e salt 16 bytes aleatório por envelope. Medir 64/128/256 MiB e 3–6 passagens com paralelismo 1/2/4; selecionar após benchmark e análise da implementação (p não implica necessariamente threads nativas). Proposta para formato V1: piso m=64 MiB, t=3, p=1, teto m=256 MiB, t=10, p=4 e um KDF simultâneo por processo; limites superiores são barreira de recursos para cabeçalho não confiável, não recomendação de uso. Se houver perfil legado abaixo do piso, não aceitar silenciosamente; definir fluxo explícito de compatibilidade/migração em versão futura. Não permitir ajuste arbitrário pelo usuário.

Validação antes de alocar: versão, tipo Argon2id, tamanhos, m/t/p, aritmética com overflow checado e comprimento de senha. Senha candidata: mínimo 12 caracteres Unicode, incentivar frase longa e exclusiva, máximo 1024 bytes UTF-8, permitir colar senhas de gerenciador; sem truncar, normalizar, converter caixa ou remover espaços silenciosamente. Definir contagem Unicode com 01/03. Atraso progressivo de falhas somente na aplicação (proposta 1 s a partir da terceira, dobra até 30 s; reset ao sucesso, sem bloqueio permanente); não contabilizar erros de I/O como tentativas incorretas. Não armazenar identificadores de senha. Nenhuma rede ou MFA remoto.

Recuperação: 32 bytes de entropia do SO, codificação humana Base32 RFC 4648 com agrupamento visual e validação de comprimento/alfabeto/padding previsto; formato e teste de digitação pendentes. Chave de recuperação não é senha de usuário e não passa por KDF lenta necessária para senha de baixa entropia; HKDF com salt e label específicos. Nunca reutilizar entre cofres, nunca gerar de senha, nome, UUID ou data. Exibir de forma deliberada apenas na geração/regeneração, verificar confirmação (reentrada), não persistir texto puro, não enviar a chat, recomendar guardar offline separado do cofre e da senha. Não permitir simplesmente copiar secret automaticamente para clipboard/histórico. Se geração falhar, abortar criação em vez de recorrer a RNG inferior.

### 4.3 Ciclo de vida

| Operação | Proposta e pós-condição |
|---|---|
| Criar | Alocar ID, RK, R, salts e nonces independentes; criar banco cifrado em staging; inicializar schema e vínculo interno; gerar envelopes + MAC; reabrir/verificar; confirmar guarda de R; publicar conjunto inteiro. Falha/cancelamento antes de publicar remove staging quando seguro, nenhum cofre incompleto fica na lista. |
| Desbloquear | Pegar lock; ler cabeçalho delimitado; KDF/unwrap via slot P; validar MAC e versão; derivar chave de DB; inicializar codec antes de qualquer consulta; conferir schema e IDs do banco; só então habilitar sessão. Errar nunca cria banco vazio ou altera cabeçalho. |
| Bloquear/fechar | Invalidar sessão e respostas pendentes; recusar novas operações; concluir commit já em curso ou rollback conforme fase; fechar handles/conexões/prepared statements; zerar buffers sob controle; liberar lock apenas após fechar (se estado bloqueado manter handle de lock é alternativa a decidir). |
| Troca de senha (normal) | Reautenticar senha vigente; novo salt/nonce e KEK-P; reencapsular mesma RK, aumentar revisão; atualizar MAC e publicar cabeçalho por substituição recuperável; manter slot R intacto. Verificar credencial nova antes de confirmar. Não recriptografar DB. |
| Recuperar acesso | R válida é credencial de autoridade equivalente a senha; provar AEAD, MAC e banco antes de aceitar nova senha; reencapsular slot P como acima; não expor senha anterior; confirmar êxito somente após persistência. Não basta criar senha nova em cima de banco inválido. |
| Regenerar chave R | Exigir reautenticação por credencial autorizada, gerar R independente, confirmar guarda, trocar envelope R e MAC de forma atômica. Senha preservada. Não revoga backups antigos. |
| Rotação real de RK | Quando houver suspeita de compromisso, migrar para novo banco cifrado com nova RK e chaves separadas; reencapsular com senha e nova R (proposta), validar cópia, publicar geração e preservar original em área de recuperação protegida até confirmação. Nunca rekey in-place sem plano de recuperação. |
| Perda das duas credenciais | Não há chave mestra de desenvolvedor, recuperação online ou bypass. Só é possível recuperar cópia que ainda tenha credencial válida. |

Trocas de credencial e rotação só devem reportar sucesso após validação durável da geração publicada. Credencial antiga não abre **geração ativa reencapsulada** (via aplicação), mas quem possui cabeçalho antigo e mesma RK pode obter acesso ao banco atual se a RK não foi rotacionada. Em caso de compromisso, a simples troca de senha não é revogação criptográfica; a UI explicará a diferença. Arquivos antigos, caches e backups permanecem sob sua política de segurança; não garantir eliminação física.

### 4.4 Gestão de memória e sessão

Crypto possui tipos opacos de segredo não Clone/Debug/Serialize por padrão; empréstimos breves e, quando inevitável, buffers de tamanho controlado com limpeza no Drop e em erros/cancelamento. Preferir heap dedicado com capacidade fixa e evitar realocações, duplicação de strings e captura por closures; limpar senha e KEK imediatamente após uso; raiz eliminada após derivar subchaves quando possível, ou mantida somente em objeto de sessão privado se operação exigir reencapsular (preferir reautenticar e derivar novamente, sem RK residente). Storage recebe K-db por handle controlado, não por DTO; recovery usa handle interno/serviço crypto, não exportação de RK. Operações em andamento conservam só segredos necessários até ponto seguro. Ativar recursos de limpeza de memória do codec quando suportados e medir custo.

Zeroize mitiga resíduos de buffers próprios, não cópias anteriores na stack, registradores, FFI, alocador, componentes GUI ou kernel [R11]. Avaliar VirtualLock em buffers críticos como best effort; falha não se converte em promessa de proteção. Desabilitar/minimizar dumps específicos da aplicação quando permitido pelo ambiente e documentar pagefile/hibernação; não alterar configurações globais do Windows sem autorização. Nenhum segredo em panic, backtrace pública, relatório, clipboard automático, log SQL ou telemetria. GUI mascarada não é isolamento; limpar campo/controlador, modelos intermediários e views. Teste de canários apenas em laboratório com segredos fictícios.

## 5. Formato, integridade e persistência

### 5.1 Estrutura física candidata

Cofre como diretório com extensão `.myanother` (UX a negociar), contendo gerações e arquivo de seleção. Alternativa de arquivo único com cabeçalho antes das páginas exigiria VFS customizada ou contêiner temporário e aumenta risco; evitá-la na Foundation. O backup é um arquivo transferível independente. App pode manter índice local mínimo de caminhos/IDs recentes (opt-in; sem nome interno de cofre nem workspace), preferências globais de tema/idioma, sem dados sensíveis. Considerar rótulo externo opcional explicitamente público; nome real só dentro do banco.

```text
<id-ou-rotulo-publico>.myanother/
  active.meta                    # cabeçalho autenticado, inclui geração ativa
  vault.lock                     # somente mecanismo de exclusão, conteúdo não secreto
  generations/
    <generation-id>/vault.db     # SQLCipher
    <generation-id>/vault.db-journal  # transitório; nunca apagar arbitrariamente
  staging/                       # arquivos incompletos, todos os dados cifrados
  recovery-pending/              # gerações/cabeçalhos protegidos de operação interrompida
```

Paths são fixos ou IDs formalmente validados, jamais caminhos absolutos ou relativos arbitrários de metadados entrantes. Extensão não é proteção. Externamente visíveis: existência, UUID/IDs técnicos, tamanho, timestamps do filesystem, versões e perfil, salts/nonces, quantidade/tipo de slots, MAC e ciphertext. Não expor nomes privados, workspace, senha, dados internos, histórico conteúdo ou razão de falha detalhada.

Cabeçalho V1 (sem mapa definitivo de bytes): magic; versão do container; comprimento limitado (proposta máximo 64 KiB); identificador do cofre 16 B; identificadores de geração física e geração da chave; revisão de cabeçalho u64 sem wrap, perfil SQLCipher; slots P/R com tipo, versão, identificador KDF, parâmetros, salt, nonce, envelope (RK de 32 B + tag 16 B); MAC 32 B sobre todos os bytes canônicos anteriores. Definir endianness, ordem/tipos rígidos, rejeitar campos duplicados, flags/reservados desconhecidos, trailing data, versão não suportada e tamanhos fora de limites antes de derivar chave. Todos os campos de segurança estão autenticados pelo MAC após extração da RK. Nenhum parâmetro não autenticado vira comando SQL arbitrário. Validação de formato e integridade independentes. Algoritmos selecionados por enum allowlist.

Banco interno: identidade de cofre e geração física/de chave na tabela de metadados, schema version independente e compatível com perfil externo; workspaces, preferências internas e revision/generation de snapshot. Não vincular revisão de cabeçalho ao schema do banco, pois troca de senha só toca cabeçalho. A identidade interna deve coincidir com active.meta após abertura. Nenhuma tabela funcional de notas/agenda/finanças. IDs, nomes e restrições de workspaces serão definidos por 01; constraints, foreign_keys ON e transações exigidas para invariantes. Dados não confiáveis nunca acionam execução de extensão, SQL dinâmico ou schema migration automaticamente.

### 5.2 Transações, temporários e locking

- Abrir apenas geração selecionada depois do lock e validação; modo existente sem CREATE. Criação só no staging com nome exclusivo. A chave/profile são definidos antes de tocar o banco [R2]; falhar fechado se configuração não puder ser comprovada.
- Um worker de armazenamento por cofre ativo (01 decide se vários cofres simultaneamente; proposta somente um desbloqueado por vez). Uma conexão proprietária do worker; filas limitadas, requests sequenciais e transações curtas. Sem conexão compartilhada com GUI. IDs de operação e epoch de sessão impedem respostas atrasadas de ressuscitar dados depois de bloquear/trocar.
- Iniciar com journal_mode=DELETE, synchronous=FULL ou EXTRA após benchmark, foreign_keys=ON; não desligar journal nem usar MEMORY/OFF como journal permanente. Rollback journal inclui páginas cifradas via codec; header permanece técnico [R1]. Configurar temp_store=MEMORY e build com SQLITE_TEMP_STORE=2 ou 3 (validar opção efetiva e impedir override inseguro, preferindo 3 se suportado). Ordenações/consultas grandes com limites para evitar OOM. Verificar temporários reais, inclusive VACUUM, statement journal, índices e exportações. Não habilitar trace/load_extension.
- WAL é opção futura se benchmark justificar. Cifrar páginas no WAL via SQLCipher; SHM e headers podem expor metadados. Testar checkpoint, crash e leitura externa; nunca transferir banco ativo isoladamente. WAL não é suportado para acesso distribuído por filesystem de rede [R5].
- Lock exclusivo no Windows via handle/LockFileEx ou equivalente, escopo por identidade física canônica do diretório/arquivo, não só UUID/path textual; considerar alias, case, junction, hardlinks e reparse points (recusar caminhos de cofre atravessando reparse points não permitidos; verificar handles e identidade antes/depois). Proposta: uma instância detém lock enquanto cofre aberto, segunda retorna Busy; crash libera lock de kernel, arquivo lock remanescente não prova ocupação. Não forçar desbloqueio ou remover lock alheio.
- Cofres ativos em NTFS local; bloquear UNC/rede e diretórios sincronizados conhecidos, dispositivos não homologados e caminhos fora do escopo autorizado. Backup em mídia verificada, inclusive removível, após testar filesystem/durabilidade; preferir NTFS. Não prometer detectar toda sincronização/hostilidade local. Nunca perseguir symlink em limpeza ou extração; destino novo, IDs restritos, limites de comprimento e tamanho, espaço e volume conferidos.

### 5.3 Alterações atômicas e migrações

Transações SQLite tratam atomicidade **dentro de um banco** sob premissas de I/O [R13]; não oferecem transação multi-arquivo da aplicação. Usar protocolo de staging + publicação por ponto único (active.meta). Em NTFS, escrever e fechar arquivos candidatos, flush das escritas (FlushFileBuffers), validar reabertura e identidade, preparar novo cabeçalho/MAC e persistir; substituir active.meta com operação de substituição Windows testada (ReplaceFileW com cópia anterior de recuperação quando aplicável), verificar resultado inclusive erros parciais, reabrir geração selecionada e só então confirmar. Em criação, publicar novo diretório completo no mesmo volume sem sobrescrever destino existente. ReplaceFileW não assegura por si só durabilidade universal, e flag WRITE_THROUGH não é suportada [R14]; definir e validar ordenação/flush de arquivos e metadados, protocolo de recuperação para todas as fases, sem depender de rename cross-volume. Não alterar arquivo ativo por concatenação/copiar por cima.

| Fase interrompida | Comportamento na abertura |
|---|---|
| Antes de staging completo | Cabeçalho ativo anterior permanece; candidato não publicável. |
| Candidato completo, antes da troca | Manter ativo anterior; candidato órfão é identificado sem descifrar/excluir automaticamente. |
| Erro durante troca/estado incerto | Bloquear escritas; preservar ativo, anterior e candidatos; verificar quais existem, identidade e MAC com credencial. Recuperação explícita guiada, não fallback automático. |
| Após troca, antes de confirmação | Verificar active.meta e geração referida; se íntegra, concluir operação; se não, entrar em recuperação. |
| Após confirmação | Geração anterior pode ser retida como recuperação por política aprovada; limpeza só após validação, sem promessa de secure erase. |

Nunca promover geração só por ter maior timestamp ou tentar credencial antiga silenciosamente diante de senha incorreta. Cabeçalhos anteriores só são acessíveis em fluxo explícito de recuperação com aviso de credenciais históricas. Manifesto local de estado/intent não autenticado é somente pista para diagnóstico, não fonte de autoridade. Proposta concreta é manter candidatos por transação/geração com nomes exclusivos e cabeçalho candidato autenticado, persistir a referência anterior e inventário seguro de estágios; validar sempre os próprios artefatos. A revisão deve fixar checkpoints de crash, algoritmo exato de commit e política de descarte antes de implementação.

Migração de schema: distinguir versão app, formato de cabeçalho, perfil do codec e schema; rejeitar futuras incompatíveis sem modificar. Criar backup pré-migração autenticado; gerar candidato cifrado consistente em outra geração, migrar em transação, atualizar versão só no commit, validar constraints + integridade de páginas e identidade, trocar active.meta pelo protocolo acima. Para upgrade criptográfico/rotação, criar destino SQLCipher com perfil/chave novos e usar exportação suportada, não exportar para plaintext. Não fazer downgrade automático; recuperação de versão anterior usa backup/restauração explícita, com ciência de possível perda das alterações posteriores. Se espaço insuficiente, mídia indisponível, erro de integridade ou falha de etapa, cancelar preservando original. Nunca rodar vacuum/reparação automática sobre original danificado.

### 5.4 Política de bloqueio e erros

Proposta (pendente): após 5 min de inatividade relevante; ação manual, ao trocar/fechar cofre, bloqueio de sessão Windows, suspensão/hibernação. Não renovar timer por tarefas de fundo. Ao retomar, iniciar bloqueado; eventos Windows são best effort, desligamento abrupto não garante callback. Enfileirar um evento de bloqueio prioritário: esconder dados imediatamente e invalidar token de sessão; impedir novas operações; se escrita não começou commit, cancelar/rollback quando seguro; se commit começou, esperar resultado dentro de prazo e não declarar rollback falso; fechar recursos e limpar. Durante falha de fechamento permanecer inacessível na UI, `FalhaDeBloqueio` sem dizer "cofre bloqueado com segurança"; permitir retry/encerramento seguro, nunca reativar sessão antiga automaticamente. Timeout proposto 5 s para tentar drenar, sem matar thread/forçar retirada da chave durante commit; informar operação em finalização. Se processo travar, procedimento controlado a definir em 01, sem alegar garantia de memória.

| Código semântico (proposta) | Mensagem segura pt-BR para 03 |
|---|---|
| CredentialOrHeaderInvalid | Não foi possível desbloquear. Verifique a credencial ou use a recuperação. |
| IntegrityFailure | A integridade do cofre não pôde ser confirmada. Nenhum reparo automático foi realizado. |
| UnsupportedFormat / UnsupportedEngine | Esta versão não pode abrir o formato do cofre com segurança. |
| Busy / LockFailed | O cofre está em uso ou não pôde obter acesso exclusivo. |
| InsufficientSpace / DestinationUnavailable | Não há espaço suficiente ou o destino está indisponível. Os dados originais foram preservados quando verificável. |
| StorageFailure / CommitUncertain | A operação não pôde ser confirmada. Verifique o estado via recuperação antes de tentar novamente. |
| Cancelled | Operação cancelada antes da confirmação. |
| LockIncomplete | O acesso foi ocultado, mas o fechamento seguro ainda não foi confirmado. |
| BackupNotVerified | A cópia ainda não foi verificada; não use como única recuperação. |
| RecoveryRequired | Há uma operação interrompida. Preserve os arquivos e siga a recuperação. |

Senha incorreta e falha de autenticação do cabeçalho anterior ao desbloqueio não devem criar oráculo detalhado na UI. Diagnóstico só com códigos/event IDs, fase e categoria de I/O autorizada, sem query, valores, segredo, nome privado ou caminho completo. Caminho escolhido pode aparecer apenas na tela autorizada para ação do usuário, não em diagnóstico público. Ausência de dados no log não prova ausência em memória.

## 6. Backup, verificação, retenção e recuperação

### 6.1 Formato e consistência

Candidato: arquivo binário `.myanother-backup` versionado (extensão pendente); cabeçalho de backup com magic, versão, backup_id aleatório, ID do cofre, geração de chave e física do snapshot, perfil, schema, tamanhos delimitados e data técnica; cópia do cabeçalho de credenciais específico do snapshot, banco SQLCipher autossuficiente cifrado e MAC final HMAC-SHA256 de todos esses bytes com subchave de backup derivada de RK e backup_id. Um contador/seq interno pode ajudar histórico mas não prova frescor. Não colocar informações privadas em manifesto externo ou nome do arquivo. Não extrair ZIP arbitrário: formato com componentes fixos delimitados, parsing streaming, limites de arquivo/overflow e espaço. Proposta tamanho máximo inicial do banco 2 GiB e do backup ligeiramente superior conforme overhead de cabeçalho; medir antes de fixar. Backup com mesma raiz e credenciais históricas contém dados cifrados, não camada redundante de cifragem integral; MAC de todo o snapshot detecta troca, truncamento, alteração e associação incorreta no artefato. Seu conteúdo continua protegido pelo codec. MAC de backup não é assinatura pública.

Procedimento recomendado para Foundation, primeiro validar alternativa de **snapshot frio controlado**: com sessão autenticada e lock exclusivo, pausar fila de escrita, concluir/rollback transações, fechar todas as conexões (se WAL futuro, checkpoint bem-sucedido e sem pendências antes de fechar), certificar estado consistente e ausência de hot journal; congelar cabeçalho correspondente, copiar banco cifrado fechado para staging e retomar conexão/filas após snapshot local seguro. Não copiar só DB aberto. Reabrir snapshot com chave correspondente e executar verificação completa. Alternativa para concorrência futura: SQLite Online Backup API/rusqlite backup ou sqlcipher_export para destino pré-chaveado; documentação SQLite [R15] só demonstra consistência SQLite, não prova criptografia SQLCipher da combinação real; validar com gates plaintext e integridade antes de preferir. Não usar VACUUM INTO ou exportação sem codec/configuração de destino demonstrados.

Publicação: criar arquivo temporário exclusivo no volume do destino, escrever os componentes cifrados e MAC de forma streaming, flush, fechar, reabrir e validar com credencial/subchave disponível; checar vínculo do manifesto, AEAD/MAC do cabeçalho, MAC de conteúdo em tempo constante, abertura SQLCipher e `cipher_integrity_check` (interpretar contrato do release, ausência de falhas e HMAC ativo), `integrity_check` = ok, foreign_key_check vazio e invariantes. Em verificação com cópia temporária, copiar apenas bytes cifrados para staging de volume aprovado. Publicar nome definitivo sem sobrescrever backup anterior. Se destino cair, manter backup anterior e marcar parcial não restaurável até verificar; nunca contar temporário como backup válido. Após publicação revalidar leitura/estado no destino. Logs registram somente IDs/resultado. No cancelamento, remover apenas arquivos próprios incompletos quando seguro. Autenticar **antes** de promover; leitura sem credencial só valida estrutura superficial e não equivale a backup verificado.

### 6.2 Agenda e retenção (não homologadas)

| Proposta do baseline | Avaliação/recomendação |
|---|---|
| A cada 24 h | Intervalo razoável para uso pessoal inicial, contado desde último backup automático verificado; não é garantia de RPO 24h. Executar somente app em execução, cofre desbloqueado e sessão segura, destino disponível e fila em ponto seguro. Se ainda estava bloqueado/desligado, marcar pendência e fazer um backup assim que condições permitirem; não desbloquear sozinho nem guardar segredo para agenda. |
| 7 diários, 4 semanais, 3 mensais | Política inicial aceitável: manter último backup automático verificado de cada um dos 7 dias, 4 semanas ISO e 3 meses (calendário UTC proposto), união de IDs sem cópias duplicadas; reter último válido independentemente de idade. Marcar manual e pré-migração como protegidos da poda automática por padrão. Limite real depende de tamanho/espaço. Não fabricar backups nos períodos sem execução. |
| Pré-migração | Obrigatório como gate proposto para toda migração de schema/codec/rotação; manter protegido até confirmar migração e política posterior; abortar se não houver snapshot verificado. |
| Destino externo personalizável | Recomendado: disco distinto, removível desconectado e, se possível, segunda cópia independente offline. Não manter única chave junto do único backup. Validar volume e disponível/política de espaço; sem rede. |

Poda somente após publicar e verificar novo backup e determinar conjunto sobrevivente; nunca remover último válido ou protegido, nunca percorrer arquivo estranho/symlink; exclusão manual com confirmação de identidade/destino. Sem segredos necessários à retenção: não confiar em timestamps externos manipuláveis como evidência de integridade. Requer verificação autenticada na sessão ou registros autenticados; catálogo externo é índice informativo, não autoridade de exclusão. Falhas: sem espaço, mídia ausente, erro de I/O, sessão bloqueada → pendência/avisos sem loop infinito, preservar histórico; tentativa inicial sob demanda ao retomar, backoff proposto 15 min em falhas transitórias, opção manual. Regressão do relógio: não podar por datas futuras/tempo incerto; próxima execução segura a confirmar. Nenhuma tarefa do Windows que desbloqueia automaticamente, nenhuma transferência externa automática por rede.

### 6.3 Credenciais históricas e restauro seguro

Backup contém envelopes e parâmetros do instante capturado. Troca posterior de senha ou R não altera arquivo imutável. Se senha atual não funcionar num backup antigo, é necessária senha ou R válida **naquele snapshot**. Não tentar todas as credenciais, não reescrever históricos silenciosamente. Recomendar gerar backup novo imediatamente após alteração de credencial e avisar que credenciais antigas permanecem úteis/arriscadas. Rotação real de RK protege dados futuros, não cópias preexistentes. Perda de senha e chave histórica pode tornar certos backups permanentemente inacessíveis mesmo se cofre atual funciona.

Fluxo:

1. Selecionar arquivo e destino; leitura inicial segura de formato/tamanho, sem alterar nada. Pedir senha ou chave de recuperação do backup, não presumir senha vigente. Confirmar cabeçalho, MAC completo e integridade SQL/identidade. Se corrompido, parar; não abrir parcial como sucesso.
2. Mostrar data autenticada do snapshot, identificação, compatibilidade e aviso de dados posteriores não incluídos. Por padrão restaurar em pasta nova e vazia. Se ID já existe, não abrir simultaneamente como dois cofres independentes; escolher substituição autorizada ou clone explícito com novo ID e RK (nova senha/R e recriptografia com atualização de identidade). Clone é proposta opcional sujeita a escopo 004.
3. Para substituir existente, fechar sessão em segurança, obter lock do alvo, exigir autorização do operador via reautenticação do cofre alvo quando íntegro e confirmação forte; alvo inacessível/corrompido fica preservado, proposta restaurar separadamente em vez de sobrescrever sem autenticação. Fazer backup verificado do alvo antes de substituir quando possível; se corrompido preservar bytes/artefatos originais em geração isolada, sem exigir destruir original. Avisar se não foi possível verificar a cópia do alvo.
4. Criar candidato no volume alvo. Usar chave obtida do backup para validar o snapshot. Recomenda-se que restauro publicado use nova RK e novas credenciais (senha escolhida e R gerada/confirmada), formando nova geração do mesmo ID de cofre em substituição, ou mantendo ID do backup na recuperação separada sem conflito. Isso evita reativar credenciais antigas implicitamente; alternativa de manter credenciais exatas exige autorização explícita e aviso. Migrar candidato somente se necessário e com compatibilidade conhecida; nenhum plaintext intermediário.
5. Verificar candidato inteiro, contexto e nova credencial; publicar por protocolo do §5.3; não sobrescrever arquivos um por um nem promover parcial. Manter original recuperável até confirmação. Se checagem falhar, original permanece, ou estado incerto é tratado explicitamente. Não declarar sucesso enquanto não houver confirmação; destruir candidato apenas se sua identidade segura for conhecida. Restauro em outro computador Windows não depende de conta de origem, DPAPI, internet ou segredos do desenvolvedor.

Diferenciar recuperação de acesso (novo envelope P no cofre existente, sem restaurar conteúdo) de restauração de dados (snapshot). Guardar R separadamente; perda de disco **com** R, mas sem backup, não recupera conteúdo destruído. Testar restore de verdade, não apenas ter arquivo ou checksum.

## 7. Contratos semânticos propostos para 01 e 03

Não são assinaturas Rust homologadas; sem dependência GUI→crypto/storage. Grafo preserva baseline: app compõe core, gui, storage, recovery; gui→core; storage→core,crypto; recovery→core,storage,crypto; crypto não importa Core/GUI; core não importa adaptadores. 01 define portas/tipos públicos após revisão. 02 implementará apenas quando MA-FND-006/007 autorizadas. Uma sessão é capacidade opaca associada ao vault_id e epoch; nunca contém bytes exportáveis de chave. Core decide autorização/transições; worker 02 possui handles e segredos. Cada operação tem operation_id, vault_id (quando conhecido), epoch, fase, resultado tipado; progresso não carrega segredos.

| Operação/porta | Entrada semântica | Resultado / invariantes |
|---|---|---|
| create/open/probe | Caminho autorizado, metadados mínimos; segredo de vida limitada para criar | Probe não valida credencial nem revela nomes internos; create publica de forma consistente; open existente não cria. |
| unlock | ID/caminho, credential kind P/R conforme fluxo, segredo transferido por propriedade única ao worker, op_id | Sessão opaca só após AEAD/MAC/DB/ID; failure sem efeitos de escrita. R em fluxo de recuperação separado. |
| transact_workspace/settings | Sessão/epoch, comando de domínio validado, revisão esperada opcional | Commit ou rollback; resultado tipado e revisão/ID; sem SQL bruto nem chave na porta. |
| lock/close/switch | Sessão, motivo, operation_id | Nova entrada bloqueada/invalidação; Locked somente após confirmação de limpeza sob controle e fechamento; switch só abre segundo após conclusão segura. |
| change_password / regenerate_recovery | Sessão, reautenticação, novo segredo; confirmação de guarda em duas fases | Rewrap e MAC publicados; falhas não desativam legitimamente slot antigo sem geração nova confirmada; R exibida apenas na entrega privada temporária. |
| rotate_root | Reautenticação, escolha de novas credenciais, confirmação e espaço | DB candidato verificado e commit de geração única; backups históricos listados como risco; longa tarefa exclusiva. |
| create_backup | Sessão válida, destino confirmado, razão manual/auto/pré-migração | SnapshotID e verificado/pendente/falha; sucesso só se publicado e validado; destino não sobrescrito. |
| verify_backup | Arquivo e credencial válida do snapshot ou capacidade de verificação autenticada | Estrutural ou criptográfico + SQL (distinguir badges); não altera backup. |
| restore_backup | Snapshot validado + credencial, destino autorizado, modo novo/substituir, novas credenciais, confirmação | Estado de stage/validação/publicação; resultado de commit ou incerto; original preservado até validação. |
| recover_access | R válida do cofre, nova senha e confirmação | Nova senha via rewrap; R continua válida salvo rotação; nenhum bypass; banco não alterado. |
| get_status / cancel | operation_id + epoch | Cancelamento cooperativo antes do commit; após ponto de publicação retornar too late ou resultado incerto, nunca mentir que foi revertido. |

Idempotência: leituras repetíveis; mutações recebem operation_id, não reexecutar sem consultar status depois de timeout/CommitUncertain; criação/backup por IDs únicos e destino exclusivo. Core deve decidir contrato de idempotência persistente para comandos de escrita; evitar prometer exatamente uma execução com crash sem journal de operação. Linhas de log sanitizadas correlacionam operação sem conteúdo. Não serializar campos de segredo em mensagens/eventos; como entregar R à UI é exceção controlada: canal de exibição único de vida curta sem clone/Debug; encerrar exposição ao confirmar/cancelar/bloquear.

### 7.1 Estados a harmonizar com 03

| Estado | Comportamento obrigatório esperado |
|---|---|
| SemCofre / Bloqueado | Lista mínima pública; não mostrar títulos de workspaces privados, cache de conteúdo ou dados anteriores. |
| Criando / Desbloqueando | Formulário mascarado, limpar senha ao transferir ao worker; indicador sem segredo. Botão cancelar apenas enquanto cancelável. |
| Desbloqueado | Acesso por sessão/epoch; expirar conforme política; permitir backup manual e avisar pendência. |
| Gravando / Backup / Verificando / Migrando / Restaurando / Rotacionando | Progresso por fase, sem tempo fabricado; informar quando não pode cancelar; proteger navegação; invalidar resultados obsoletos. |
| Bloqueando | Ocultar conteúdo de imediato; spinner/aviso de finalização. |
| FalhaDeBloqueio / CommitIncerto | Sem dados privados ou novas escritas; retry seguro ou recuperação; jamais badge de segurança concluída. |
| FalhaRecuperável / IntegridadeFalhou | Orientar preservação e backup; não apagar/formatar por padrão; não expor detalhes criptográficos. |
| Recuperação / Confirmação de chave | Exibição única, ocultar ao sair; sem copy automático, senha/chave não persistida; orientações de guarda separada. |

03 deve diferenciar "backup existente", "estrutura legível", "verificado com credencial" e "restauração concluída". Avisos críticos: trocar senha não altera backups antigos; perder ambas as credenciais pode ser irreversível; backup no mesmo disco não protege contra perda física; restauração pode perder modificações posteriores; cofre bloqueado não garante proteção contra malware.

## 8. Matriz de testes futuros — não executados

Todos com dados/segredos sintéticos; registro de ambiente, versões/features efetivas, fixture seed não secreta, operação, saída sanitizada e artefatos. Windows real/VM limpa e testes de falha injetada. Nenhum PASS atual; cada teste é critério de aceite candidato.

| ID | Cenário | Critério objetivo de aceite |
|---|---|---|
| S01 | Codec ausente/SQLite comum | 100% dos opens/criações recusados antes de persistir dados; fixture nativa ilegível sem chave; cipher_version correto. |
| S02 | Senha incorreta, vazia, Unicode/limites | 0 sessões e 0 alterações de conteúdo/credenciais; 100 tentativas sintéticas erradas; senha correta abre; sem mensagens que distingam falha de AEAD de credencial inválida. |
| S03 | R inválida e válida | Inválida rejeitada sem alteração; R válida redefine senha, nova abre, antiga não abre via geração ativa; banco preservado. |
| S04 | Envelope/tag/salt/parâmetros/ID/versão adulterados | Rejeitar 100% dos casos de mutação autenticada; não criar banco nem ativar sessão; KDF acima dos limites recusado antes de alocar. |
| S05 | Página, HMAC, truncamento, alteração de manifesto | Falha de leitura/verificação nas regiões exercitadas; backup adulterado nunca promovido; verificar páginas não tocadas pela abertura normal em verificação integral. |
| S06 | Isolamento de cofres A/B com mesma senha | IDs, RK e salts distintos (fixtures instrumentadas sem log de chaves); envelope/db trocados falham; nenhum workspace A retornado por sessão B. |
| S07 | Atomicidade de criação/troca de senha/R | Crash/fault em cada estágio de publicação, com ≥10 repetições por checkpoint: anterior ou nova geração válida identificável; nunca combinação invisível; estado incerto bloqueia. |
| S08 | Escrita interrompida, journal quente | ≥10 interrupções por ponto de transação; após reabertura conjunto anterior ou novo completo, integrity_check ok; sem apagar journal manualmente. |
| S09 | Falha migratória e rotação de RK | Interromper antes/durante/depois de commit e troca; não perder original; schema/ID e dados coerentes; credenciais de gerações correspondentes funcionam; gerações misturadas recusadas. |
| S10 | Disco cheio, ACL, I/O, mídia removida | Injeção em criação, writes, flush, cópia, replace e poda; nenhum falso sucesso; manter último backup válido e original ou estado recovery explícito. |
| S11 | Ausência de plaintext em artefatos | Inserir canários únicos sintéticos UTF-8/UTF-16 e credenciais de teste; varrer DB/journal/WAL/se existente/SHM/temp/staging/backup/export/log/relatório por canários e cabeçalhos SQLite onde não previstos; zero ocorrências de dados sensíveis de fixture. Exercitar sorts, transações, falhas, vacuum/export e restauração; documentar que não prova ausência universal (dados comprimidos, RAM, SO etc.). |
| S12 | Verificação e restauração offline em Windows limpo | Backup auto/manual completo, abrir apenas com credencial do snapshot sem acesso ao PC origem/rede; igualdade lógica dos workspaces/configurações, integrity_check ok e foreign_key_check vazio; nenhuma substituição antes de verificação. |
| S13 | Backups antigos, perda de credenciais | Histórico abre com credencial própria; nova após rewrap não abre antigo salvo R que ainda corresponda; sem ambas não há recuperação artificial; novo backup validado após alteração. |
| S14 | Retenção/agenda simulada | Relógio simulado cruza dia/semana/mês, desligado, bloqueado, mídia ausente, regressão; união 7/4/3 preserva último válido e protegidos, não conta parcial, sem exclusão fora do próprio diretório, pendência quando não executável. |
| S15 | Concorrência/alias/lock | Duas instâncias, paths aliases e junctions; só um writer, segunda Busy, crash libera handle; sem traversal, sem remover lock de outro. |
| S16 | Bloqueio, troca, suspensão, resposta tardia | UI esconde dados imediatamente; nenhuma operação com epoch antigo após invalidar; sem dados após retomar; lock incomplete explícito quando fechamento falha; sem KDF/backup automático desbloqueando sozinho. |
| S17 | Restore com conflito e cancelamento | Destino existente não é sobrescrito por padrão; cancelamento pré-commit deixa original e último backup intactos; após commit não reporta falso cancelamento; novas credenciais confirmadas em restauro conforme política. |
| S18 | Formato malicioso/fuzz/parser | Seeds de truncamento, duplicatas, overflow, tamanhos extremos, versões desconhecidas e path traversal; sem panic, sem alocar além dos limites, sem escrita fora do staging, sem executar SQL arbitrário. |
| S19 | Memória e logs | Testes unitários de wrappers em drop/erro, inspeção de tráfego/log fictício, captura controlada de dump em laboratório para avaliar resíduos; zero canários persistidos pela app em diagnósticos. Registrar resíduos de memória encontrados, sem promessa de limpeza total. |
| S20 | Rollback válido antigo | Snapshot íntegro anterior pode ser aceito apenas conforme política de abertura/restauração; sinalizar divergência quando índice local confiável indicar, demonstrar limitação se todos os arquivos revertidos. Não exigir detecção impossível. |
| S21 | Backup ativo consistente | Escritas concorrentes simuladas antes/durante snapshot; snapshot igual a um estado transacional completo; banco/journal temporário sem plaintext; zero backups publicados inválidos. |
| S22 | Build e empacotamento Windows | Rodar benchmark §3.2, conferir versões e features do codec e licenças, executar app sem rede em VM limpa; nenhuma biblioteca inesperada ou carregada de pasta controlável pelo cofre. |

Falha em S01–S12/S15–S19/S21–S22 ligada à segurança ou preservação de dados bloqueia homologação. S13/S14/S20 também devem cumprir a política aprovada para Foundation. Não usar somente busca de strings como evidência de segurança; combinação de testes criptográficos, integração, fault injection e revisão de desenho é necessária.

## 9. Decisões pendentes para MA-FND-004

IDs locais de proposta, não alteram MA-DEC-001 a 009.

| ID | Decisão requerida | Recomendação 02 / alternativa |
|---|---|---|
| SEC-P01 | Motor/stack e toolchain Windows | SQLCipher Community + rusqlite vendorizado; avaliar Windows x64, OpenSSL suportado, MSRV/ABI e gates; SQLite3MC como reserva. |
| SEC-P02 | Licença do produto e transitivas | Apache-2.0 a considerar com 01/00; revisão SPDX/SBOM e redistribuição C/SDK antes de decisão. |
| SEC-P03 | Hierarquia e suite | RK 256, HKDF com domínios, XChaCha20-Poly1305, Argon2id e HMAC; validar versão/codec raw key e alternativas AES-GCM. |
| SEC-P04 | KDF e senha | Piso/teto §4.2 e calibração futura; mínimo 12 caracteres, máximo 1024 bytes, sem normalização silenciosa; aprovar benchmark e interpretação Unicode. |
| SEC-P05 | Recuperação e rotação | R independente, codificação Base32 e confirmação; diferenciar rewrap e rotação raiz; exigir novas credenciais em rotação/restauração por padrão. |
| SEC-P06 | Formato/names/limites | Diretório .myanother, backup único .myanother-backup, metadados técnicos mínimos; limites iniciais e rótulo público opcional. |
| SEC-P07 | Durabilidade e locking | NTFS local, worker único, journal DELETE/FULL, publicação por active.meta e protocolo de crash; aprovar retenção de gerações recuperáveis. |
| SEC-P08 | Bloqueio e concorrência | 5 min + suspensão/troca/Windows lock; 1 cofre desbloqueado, retry/drain/timeout sem falso sucesso; backoff UI não substitui KDF. |
| SEC-P09 | Agenda, retenção e mídia | 24h condicional, união 7/4/3, manual/pré-migração protegidos, externo offline; definir fuso, espaço e retenção de gerações antigas. |
| SEC-P10 | Política histórica/restauração | Credenciais do snapshot, restauro por padrão em pasta nova, nova RK/senha/R, não reativar senha antiga implicitamente, clone opcional. Confirmar modo de substituir e proteção de original. |
| SEC-P11 | Catálogo e metadados públicos | Lista mínima de caminhos/IDs; nomes privados apenas desbloqueado; optar por rótulo público informado ou lista de IDs. |
| SEC-P12 | Homologação/ameaças aceitas | Aceitar explicitamente limite de rollback, malware, exclusão externa, mídia e memória; aprovar gates, benchmark e revisão de segurança independente antes de uso real. |

## 10. Dependências, riscos e arquivos posteriores

| Departamento | Dependência/entrega |
|---|---|
| 00 | Resolve SEC-P01–P12, acompanha 001/003, revisa compatibilidade, licença e autorização 004; nenhuma execução automática da 006/007. |
| 01 | Define identidade de domínio, invariantes, portas, sessão/epoch, estados, worker/cancelamento, erros sanitizados, idempotência e composição; 02 depende do contrato aprovado. |
| 02 | Após autorização própria, crypto/storage (006) e recovery (007); entregar testes e evidências em Windows; não modificar Core ou GUI unilateralmente. |
| 03 | Recebe estados/mensagens, confirma como transportar e limpar segredo e R temporária, desenha confirmação de credenciais e recuperação; não acessa SQL/codec. |

Riscos remanescentes prioritários: dependências C e versão SQLite desatualizadas (auditoria e patch gate); crash multi-arquivo (staging, preservação e injeção de falha); perda de backup ou R (cópias independentes e orientação); exposição de chaves no processo/FFI (política de memória e revisão de binário); UX que confunde backup íntegro com backup existente (estados explícitos); rollback válido (limite aceito e aviso quando possível); volume insuficiente para staging/rotação (pré-checagem e abortar antes de publicação). Reavaliar modelo de ameaças ao expandir para notas/finanças/agenda.

**Arquivos entregues nesta tarefa:** somente este documento avulso. Nenhum arquivo do pacote-base foi modificado. Após revisão e aprovação pela Direção, ela poderá integrar a especificação em docs/MA-FND-002-R01-SECURITY.md e atualizar, em coordenação:
- docs/THREAT_MODEL.md: ameaças, premissas e limites aprovados.
- docs/SECURITY.md e SECURITY.md da raiz: stack, credenciais, sessão, política de divulgação futura.
- docs/STORAGE_FORMAT.md: especificação de bytes/perfis, invariantes e protocolo multi-arquivo revisado.
- docs/RECOVERY.md: formato, política, fluxo e credenciais históricas.
- docs/CONTRACTS.md, docs/ARCHITECTURE.md: portas/estados acordados por 01/02/03.
- docs/DESIGN_SYSTEM.md: fluxos e mensagens de 03 (por 03).
- docs/DECISIONS.md: novos IDs oficiais, justificativas e aprovações.
- docs/VALIDATION.md: matriz, gates, benchmark e evidência futura.
- docs/TASKS.md, README.md, CHANGELOG.md: estado e histórico somente após revisão autorizada.
- Cargo.toml dos crates, Cargo.lock, LICENSE, notices/SBOM: **somente em etapa autorizada de implementação/licenciamento**, não nesta entrega.

## 11. Referências e evidência documental

Consulta técnica: 09/12/2026 (data do projeto). URLs consultadas por busca web; versões identificadas nos resultados quando presentes. Páginas dinâmicas e branch master não são pins de build. Referências sustentam conceitos/candidatos; não provam integração Windows ou segurança do My Another. As versões exatas dos binários e de suas transitivas serão verificadas quando houver autorização. Sem dados reais.

| Ref | Fonte oficial / versão documental | Fundamentação |
|---|---|---|
| R1 | [Zetetic — SQLCipher Design](https://www.zetetic.net/sqlcipher/design/) (descrição da série 4) | Páginas AES/HMAC, envelopes de armazenamento nativos, journal/WAL e temp store. |
| R2 | [Zetetic — SQLCipher API](https://www.zetetic.net/sqlcipher/sqlcipher-api/) (API corrente; release a fixar) | Chave raw 32 B, keying antes de acesso, perfis e verificação. |
| R3 | [rusqlite manifest](https://docs.rs/crate/rusqlite/latest/source/Cargo.toml.orig) (0.43.0 observado) | Features, MIT, MSRV. |
| R4 | [rusqlite repositório](https://github.com/rusqlite/rusqlite) e [libsqlite3-sys manifest](https://github.com/rusqlite/rusqlite/blob/master/libsqlite3-sys/Cargo.toml) (0.40.0 no resultado); [SQLCipher repositório](https://github.com/sqlcipher/sqlcipher) (BSD-3-Clause observado) | Build nativo, dependências e licenças; versão SQLCipher efetiva ainda não verificada. |
| R5 | [SQLite WAL](https://www.sqlite.org/wal.html) (documentação dinâmica, recurso desde 3.7.0) | Locks, concorrência e restrições de filesystem. |
| R6 | [SQLite3MultipleCiphers](https://github.com/utelle/SQLite3MultipleCiphers), [LICENSE](https://github.com/utelle/SQLite3MultipleCiphers/blob/main/LICENSE) (branch main, release a selecionar) | Alternativa e licença MIT; exige análise de cada perfil. |
| R7 | [OpenSSL — License](https://www.openssl-library.org/source/license/) (3.0 e posteriores), [Downloads](https://www.openssl-library.org/source/) | Licença Apache-2.0 e ciclo de versões suportadas. |
| R8 | [RustCrypto argon2 0.5.3](https://docs.rs/crate/argon2/0.5.3) (índice também listava 0.6.0) | Implementação, licenças e compatibilidade a reavaliar. |
| R9 | [RustCrypto chacha20poly1305 0.10.1](https://docs.rs/crate/chacha20poly1305/0.10.1) | AEAD consolidada e licenças; auditoria de biblioteca não é auditoria do produto. |
| R10 | [RFC 5869, maio/2010](https://www.rfc-editor.org/info/rfc5869/) | HKDF para subchaves independentes. |
| R11 | [zeroize](https://docs.rs/zeroize/latest/zeroize/) e [crate](https://docs.rs/crate/zeroize/latest) (1.9.2 observada) | Limpeza mitigatória e limites de cópias. |
| R12 | [RFC 9106, setembro/2021](https://www.rfc-editor.org/rfc/rfc9106.html) | Argon2id, salts, parâmetros e perfis de referência. |
| R13 | [SQLite Atomic Commit](https://www.sqlite.org/atomiccommit.html) (documentação dinâmica) | Atomicidade condicionada ao SO/filesystem/hardware. |
| R14 | [Microsoft ReplaceFileW](https://learn.microsoft.com/windows/win32/api/winbase/nf-winbase-replacefilew), [FlushFileBuffers](https://learn.microsoft.com/pt-br/windows/win32/api/fileapi/nf-fileapi-flushfilebuffers) (Win32 API, documentação dinâmica) | Substituição, flush e falhas parciais Windows. |
| R15 | [SQLite Online Backup API](https://sqlite.org/backup.html) (documentação dinâmica) | Alternativa de snapshot consistente; integração com codec a testar. |

Referências normativas adicionais a conferir durante a revisão: RFC 4648 (codificação Base32), API do getrandom para o backend Windows e versões de HKDF/HMAC/secrecy; contrato exato de cipher_integrity_check para a release escolhida, OpenSSL MSVC vendorizado, LockFileEx, caminhos reparse e comportamento físico de flush/replace em volumes-alvo. Não atribuir resultados de testes a documentação. SQLite SEE citado apenas como alternativa conceitual, condições comerciais não auditadas. Não há análise legal conclusiva de licenças ou certificação de segurança.

## 12. Handoff para 00 — General Direction

**MA-FND-002-R01: especificação entregue — aguardando revisão.** Recomendações principais: SQLCipher/rusqlite Community com build controlado; RK aleatória por cofre, Argon2id e R aleatória envolvendo RK; subchaves específicas; proteção de toda persistência; backup cifrado verificado com credenciais históricas; restaurar candidato antes de promover; limites explícitos de malware, rollback, SSD e perdas de credencial.

**Perguntas para decisão por 00:** aprovar SEC-P01–P12 individualmente ou solicitar R02. Em especial, confirmar forma de distribuição Windows e licença; diretório de cofre e extensão; perfil inicial KDF condicionado a benchmark; regra de senha e formato de R; 24h + 7/4/3; política de rotação/backup antigo/restauro com credenciais novas; bloco de 5 min; riscos residuais aceitos. Nenhuma recomendação é homologada.

**Perguntas que 00 deve encaminhar a 01:**
1. Um cofre desbloqueado por vez e lock até fechar ou até bloquear? Como vincular session_epoch/operation_id às portas e rejeitar respostas atrasadas?
2. Qual contrato de propriedade e descarte de segredo, worker, timeout e idempotência após commit incerto? Quais erros públicos tipados?
3. Quais invariantes de IDs/workspaces, revisão de schema/estado, preferências internas e metadados públicos? Como representar estado RecoveryRequired/FalhaDeBloqueio?
4. Em restauro com mesmo ID, permitir clone com nova identidade agora ou adiar? Quem autoriza substituição do alvo e define política de gerações preservadas?
5. Quais Windows/MSRV e pipeline de distribuição; como garantir DLL/codec e features únicas? Revisão conjunta da licença.

**Perguntas que 00 deve encaminhar a 03:**
1. Qual fluxo de passagem de senha/R ao Core que reduz cópias e limpa campos? Como confirmar guarda de R sem persistir e comunicar limitações de clipboard?
2. Como ocultar conteúdo já ao bloquear, sem dizer que fechamento foi concluído, e descartar respostas obsoletas? Como apresentar operação não cancelável?
3. Como diferenciar recuperar acesso de restaurar conteúdo, credencial antiga do backup da atual e verificação estrutural de autenticada?
4. Usuário aceita rótulos públicos opcionais e nomes privados somente desbloqueados? Fluxos para backup pendente, erros sanitizados, política de retenção e substituição de cofre.

**Registro real de trabalho:** leitura do prompt anexado e documentos do ZIP; cálculo SHA-256 do pacote; consultas documentais às referências acima; redação e inspeção estática do Markdown. Não foram instaladas dependências, alterados manifests ou documentos do pacote, executados builds, benchmarks, testes criptográficos ou testes Windows, nem realizadas implementações ou publicação. Sem evidência funcional, segurança não validada. Próxima etapa do projeto: revisão MA-FND-004 pela Direção após receber 001–003; 006/007 permanecem bloqueadas até autorização e contratos homologados.

**Fim de MA-FND-002-R01.**
