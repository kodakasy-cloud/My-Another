# My Another — MA-FND-004 — Security Review R01

| Campo | Registro |
|---|---|
| Documento | MA-FND-004-SECURITY-REVIEW-R01 |
| Revisão | R01 — 09/12/2026 |
| Emissor da revisão | 02 — Cryptography & Storage |
| Destinatário | 00 — General Direction |
| Baseline | V0.0.1 Conception → V0.1.0 Foundation |
| Natureza | Parecer de revisão integrada; proposta de correção, não contrato homologado |
| Estado | **revisão integrada entregue — aguardando homologação da Direção Geral** |
| Parecer | **Favorável com ressalvas condicionantes; não autoriza implementação neste estado** |

## 1. Objetivo, fontes e limites

Confrontar as especificações dos departamentos 01, 02 e 03, reduzir a superfície de implementação da Foundation e propor resolução explícita das divergências. Preservar integralmente MA-DEC-001 a MA-DEC-009: cofres e workspaces, Windows exclusivo, senha por cofre, banco criptografado independente, recuperação completa offline, Open Source (licença exata pendente), Adaptive, escopo Foundation e monólito modular Cargo Workspace. Nenhuma conta online, telemetria, servidor, plugin externo ou módulo funcional de produtividade.

Documentos confrontados integralmente nesta revisão:

| Ref | Documento / origem | Revisão | Seções mais relevantes |
|---|---|---|---|
| A | MA-FND-001-R01-ARCHITECTURE.md — entrega recuperada pelo ID exato, versão 0, 513 linhas | R01 | §§2–6, 8–10; MA-A01–12 |
| S | MA-FND-002-R01-SECURITY.md — entrega anterior de 02, cópia de trabalho preservada | R01 | §§2–10; SEC-P01–12 |
| G | MA-FND-003-R01-GUI.md — entrega recuperada pelo ID exato, versão 0, 591 linhas | R01 | WF-01–11, §§5, 7–14; GUI-P01–14 |

As entregas A e G são as versões finais R01 localizadas pelos seus identificadores, não os prompts originais. O pacote baseline lido em MA-FND-002 é My-Another-MA-FND-001-003-R01.zip. Os pareceres anteriores são propostas, não novas decisões oficiais. Este relatório usa as referências A/S/G por seção para permitir revisão cruzada; não modifica as fontes.

**Trabalho efetivamente realizado:** leitura documental, análise de contratos, consulta técnica pontual e redação/inspeção deste relatório. Nenhum código funcional, dependência, manifesto, documento oficial, teste de integração, benchmark ou build foi executado/alterado. Não foi realizada auditoria independente de segurança nem análise jurídica conclusiva.

## 2. Parecer executivo

As três entregas são **substancialmente compatíveis** no grafo Cargo, no isolamento por cofre, na autorização de sessão, no trabalho fora da thread de UI, no princípio de falha segura, no backup condicionado à sessão e na necessidade de testar Windows. Não foi identificada necessidade de mudar o modelo arquitetural aprovado.

Todavia, a integração não está pronta para implementação sem resolver quatro bloqueadores de contrato:

1. **Entrega e transporte da chave de recuperação:** A §5.4 não autoriza exibição geral e prefere mecanismo de entrega sem bytes de recuperação na GUI; G WF-02 e §§5.1/8.2 prevê exibição transitória; S §4.2 também a propõe. A solução deve ser explícita e testável, não uma exceção implícita.
2. **Provisionamento e publicação:** A CreateVault retorna sessão já publicada; G apresenta a chave depois da etapa de criação; S exige confirmar guarda antes de publicar. É preciso separar preparação, confirmação de guarda e commit, incluindo cancelamento, suspensão e crash.
3. **Complexidade física e de restauração:** S propõe gerações físicas e ponteiro ativo para substituir banco, restaurar e rotacionar raiz. A e G preferem restaurar em novo destino e deixam substituição condicionada. Recomenda-se eliminar o gerenciador genérico de gerações da Foundation, restringindo o commit multi-arquivo a criação/restauração em diretório novo e à substituição recuperável de um único cabeçalho de credenciais.
4. **Semântica de sessão, segredos e assinatura de dependências:** há convergência conceitual, mas falta um contrato de transferência única compatível com APIs Iced potencialmente clonáveis, lease físico durante Locked, estados de operações canceladas/incertas e MSRV/build nativo efetivo. Fixar versões somente após prova autorizada; a proposta de MSRV 1.88 não comporta rusqlite 0.43.0 sem mudança de versão/piso.

**Recomendação:** homologar conceitualmente as propostas corrigidas quando 00 aprovar as resoluções numeradas deste relatório em conjunto com 01/03. Adiar troca de banco in-place, clone independente e rotação completa de raiz até tarefa específica; manter recuperação offline por chave, backups, restauração em novo destino, alteração de senha e regeneração de credencial de recuperação, com limites de revogação honestos. A decisão final e autorizações subsequentes são de Koda/Direção.

## 3. Matriz de compatibilidade e incompatibilidades

Severidade B = bloqueador da assinatura de contratos; A = risco alto antes de homologação funcional; M = ajuste de escopo/semântica. Severidade não equivale a vulnerabilidade comprovada em software (não implementado).

| ID | A / S / G (rastreabilidade) | Diagnóstico | Correção proposta / responsável |
|---|---|---|---|
| INT-01 | A §2; S §7; G §§7–8 | Compatível: Core sem dependências concretas, GUI→Core, storage→Core/crypto, recovery→Core/storage/crypto. | Manter. Recovery recebe acesso restrito via storage; nenhuma dependência storage→recovery. 01/02. |
| INT-02 | A §§2.3, 5.4; S §§4.4,7; G §§5.1,7.2 | B: Iced pode exigir mensagens Clone; segredo proprietário não pode virar string de mensagem genérica, nem resolver por Arc de String. | Entrada especializada auditada, canal de entrega único e vida curta; tokens/eventos sem bytes; gate Iced. 01/02/03. |
| INT-03 | A §5.4; S §§4.2–4.4; G WF-02, §5.1/8.2 | B: A prefere não exibir chave na GUI; S/G pedem apresentação local única. | Aprovar exceção estreita para credencial do usuário (não RK/KEK/K-db); sem artefato protegido por segredo adicional obrigatório. Alternativa dedicada só se prova de ameaça/UX justificar. 00/01/02/03. |
| INT-04 | A CreateVault e §6; S §4.3; G WF-02 | B: ordem de commit versus confirmação de guarda ambígua. | Prepare → entrega/confirmar guarda → Publish; antes de commit cancelamento preserva destino; após commit, resultado real. 01/02/03. |
| INT-05 | A §6.4; S §4.3/5.2; G WF-06 | A: liberar lock ao bloquear (S alternativa) versus reter lease enquanto aberto (A recomendação). | Reter lease sem chaves/conexões enquanto Locked; fechar libera; sem troca até encerramento. 01/02. |
| INT-06 | A §§5.1,6; S §§5.4,7; G §§5,7.2 | Convergência; terminal e revisão precisam nomes/escopo comuns. | Um coordenador, epoch de sessão, geração UI, revision persistida distintos; OutcomeUnknown revoga e exige reconciliação. 01/02/03. |
| INT-07 | A §4.2; S §5.1; G WF-05 | M: A exige workspace inicial e não último; G prevê vazio e omite exclusão. | Criar “Principal” candidato no mesmo commit; vazio apenas transitório/fixture, não estado válido autenticado; adiar exclusão. 01/03. |
| INT-08 | A §4.3; S §5.1; G WF-01/02/03 | M: catálogo opcional versus lista padrão com aliases. | Sem histórico persistido padrão; opt-in explícito para referência e alias técnico público; jamais nome interno por padrão. 00/01/03. |
| INT-09 | A §5.4,6.4; S §§5.1,5.3,6.3; G WF-10 | B: layout multigerações/substituição in-place exige protocolo complexo não necessário para restauro separado. | Diretório fixo + header único + staging; novo destino somente, preservando original. 02/00. |
| INT-10 | A §5.4; S §6.3; G WF-10 | A: clone independente e nova raiz no restore versus mesmo ID de linhagem e cópia. | Restaurar exato snapshot em destino novo, mesma linhagem/credenciais; explicar que não é novo cofre independente. Rewrap posterior opcional; clone/rotação raiz adiar. 00/01/02/03. |
| INT-11 | A CreateBackup/VerifyBackup; S §6; G WF-09, §9 | A: G permite “criado, não verificado”; S publica só depois de verificação. | Artefato parcial fica não publicado, fora do histórico válido; badge estrutural ≠ criptográfico; criado concluído apenas após verificação. 01/02/03. |
| INT-12 | A RecoverAccess; S §4.3; G WF-11 | B: autorização de recuperação em etapas versus uma submissão pareada; reautenticação pós-sucesso. | Uma operação exclusiva com R + nova senha; confirmação efetuada antes de enviar; após commit Locked e nova autenticação. 01/02/03. |
| INT-13 | A MA-A01/02/08; S §3; G §7/10 | A: piso 1.88 proposto por A/Iced versus rusqlite candidato 1.89; versão C não comprovada. | Piso provisório ≥1.89 se mantido rusqlite 0.43.0, preferir MSRV = toolchain ratificada no primeiro release ou matriz explícita. 01/02. |
| INT-14 | A §6.3; S §5.4; G WF-06 | A: 5 s é orçamento de tentativa, não garantia de fechar; suspensão durante KDF/backup. | Barreira visual imediata; cancelamento cooperativo por fase; nenhum kill como fluxo normal; bloqueio real só após descarte de recursos sob controle. 01/02/03. |
| INT-15 | A §5.1,5.6; S §5.4; G §9 | A: sem oráculo de credencial; G deve evitar mensagens de integridade prematuras. | Erro de autenticação genérico até prova de envelope/header; diferenciar I/O, incompatibilidade comprovável e integridade pós-autenticação. 02/01/03. |
| INT-16 | A §4.1,5.4; S §6.2; G WF-08/09 | M: histórico/status/destino internos versus execução após bloqueio. | Agenda e catálogo detalhado somente dentro do cofre; backup automático somente desbloqueado; pendências públicas sem metadados. 01/02/03. |

Nenhum dos ajustes exige alterar MA-DEC-001–009. A substituição em-place, clone e rotação raiz não são requisitos conceituais explícitos de MA-DEC-005. A Direção precisa aprovar a redução e não apresentá-la como renúncia permanente ao desenvolvimento futuro.

## 4. Contrato integrado de segredos e recuperação

### 4.1 Classificação e propriedade

| Material | Proprietário durante o uso | Pode sair do worker 02? |
|---|---|---|
| Senha / R digitada | Componente de entrada 03 até submissão; depois transferência exclusiva através da fachada de 01 até 02 | Apenas entrada temporal do usuário; nunca em snapshot/resultado genérico, log, cache, histórico ou armazenamento global. |
| Confirmação de senha | Formulário de vida curta; comparar sem persistência e limpar logo após confirmação | Não duplicar no comando de domínio; uma senha final é enviada. |
| Credencial R gerada (32 B aleatórios) | Crypto 02; canal dedicado temporário de apresentação local e confirmação | **Exceção proposta**: somente componente isolado de guarda, por consentimento e por uma cerimônia; nunca em DTO, evento genérico ou valor Clone. |
| RK, KEK-P, KEK-R, K-db, K-header, K-backup | Adaptadores crypto/storage/recovery no worker | Não em GUI/Core puro/app, nem em resultado, serialização ou IPC; handles internos restritos quando necessárias operações entre adaptadores. |
| SessionRef, CommandId, epoch | Core/worker/GUI conforme necessidade | Sim, como referências não sensíveis; não são provas de autenticação por si. |
| Snapshot protegido (sem chaves) | Core/GUI somente enquanto sessão válida | Apenas dados mínimos autorizados, revogáveis no nível da aplicação, não promessa de revogação de cópia física feita por malware. |

Recomendação de contrato: 01 define uma porta de **transferência de credencial** cuja semântica é consumo único; o tipo concreto de buffer pode pertencer à integração, sem dependência Core→crypto. Core não deve ler conteúdo salvo validações de política explicitamente atribuídas; 02 faz validação final antes de KDF/criptografia. O worker recebe o valor diretamente por ownership/move, não um valor que precise sobreviver em fila geral. Tipos de seed/chave privados de crypto não têm Clone, Debug que revele bytes, Serialize nem conversão para String genérica. O resultado de submissão não ecoa nenhuma credencial.

Iced 0.14 documenta TextInput com modo seguro visual, callbacks de texto e bound Message: Clone [E1]. Isso é uma **restrição real a investigar**, não prova de que o widget limpa memória nem prova de vazamento. Não usar enum genérico derivado Clone/Debug com senha, Arc<String> ou cópia de secret em Task clonável como solução de conveniência. Proposta de integração a comprovar: componente especializado com buffer de vida curta privado e evento opaco de submissão, passagem única por canal dedicado sem payload de segredo em mensagens clonáveis. Se o widget padrão precisar gerar strings temporárias para editar, registrar as cópias inevitáveis, limitar/limpar as controláveis e avaliar componente especializado ou diálogo local Windows; respeitar Iced como framework confirmado, sem substituir stack unilateralmente. Um handle clonável de transferência, se necessário, só pode consumir uma vez, com revogação, vínculo ao pedido e prazo; não pode manter segredo indefinidamente em múltiplos donos. Não afirmar ausência absoluta de cópias em memória.

**Política 03 proposta:** senha/chave digitada mascarada; mostrar senha somente por ação explícita, temporária, não durante lock; colar por gesto voluntário; proibir copiar/cortar campo secreto por padrão, inclusive menu de contexto/UIA onde controlável; não limpar clipboard alheio. Chave R gerada é visualização temporária excepcional, sem clipboard automático e sem persistência pela GUI. Auditar IME, acessibilidade, render caches, debug/panic, atalhos, notificações, título de janela, miniaturas. Segredos em buffers destinados à zeroização; considerar limpeza de áreas próprias inclusive em cancelamento e falhas. SO, GPU/renderização, paginação, hibernação e agentes externos não estão sob garantia de zeroização. Narrador deve permitir operar controles essenciais sem ler valor secreto mascarado; para chave de recuperação, acesso deliberado controlado ao passo de guarda precisa ser acessível e não ser vazamento automático.

### 4.2 Resolução da divergência de entrega da R

A opção sem bytes da R na GUI sugerida por A §5.4 tem boa intenção, mas um arquivo de recuperação criptografado por outra credencial desloca o risco e cria um terceiro segredo/formato, especialmente quando senha original foi perdida. Arquivo de chave em claro persistido pela aplicação é proibido. A proteção por DPAPI vincularia recuperação ao Windows/usuário de origem, contrariando portabilidade. Não adotar esses caminhos automaticamente.

**Preferência:** aprovar expressamente a entrega única da credencial R do usuário via componente local controlado, distinguindo-a de chave de dados. Não armazenar R em claro nem oferecer recuperação universal. R será gerada por CSPRNG, representada em Base32 padronizada, com grupos visuais e validação explícita. Guardar separadamente da senha e backup (por exemplo, anotação física segura ou gerenciador de senhas escolhido pelo usuário); nenhum export automático. Exigir confirmação de guarda mediante reentrada da credencial antes de publicar; nenhuma chave exibida após o passo ou recuperável diretamente do arquivo. A confirmação deve ocorrer em buffer efêmero, verificada por 02, sem passar R novamente à GUI por evento de resultado. Digitação da confirmação pode ser feita em etapas acessíveis sem registrar conteúdo. Revisão de 01/03 deverá definir exatamente mecanismo, encoding, prazo, comparação por biblioteca e descarte. Se não for possível implementar com os gates aprovados para Iced, bloquear a fase e apresentar alternativa dedicada à Direção; não substituir por arquivo em claro ou remover recuperação.

### 4.3 Criação e alterações em duas fases

| Fase | Autoridade | Estado/garantia |
|---|---|---|
| PrepareCreate | Core aceita destino exclusivo; 02 prepara cabeçalho/banco cifrado em staging no mesmo volume, sem publicar, cria workspace inicial | Creating / Preparando; nenhuma sessão protegida; credenciais limitadas ao worker. |
| AwaitRecoveryConfirmation | 02 fornece R ao canal dedicado; 03 solicita guarda e confirmação; resposta vinculada a operação | R existe temporariamente; cancelar, lock, prazo (candidato 5 min inatividade e limite absoluto 10 min) ou suspensão revogam e descartam staging próprio quando seguro. Sem cofre comprometido publicado. |
| PublishCreate | 02 verifica confirmação de R e abertura/consistência, fecha/flush, publica diretório exclusivo | Ponto de commit não cancelável; nunca publicar cofre sem R confirmada e configuração inicial íntegra. |
| Complete | Core recebe resultado; sessão só se autorizada e epoch vigente | Proposta abrir em Locked e solicitar nova autenticação, evitando reter a senha após toda a cerimônia. Se 00 preferir Unlock imediato, exige sessão recém-validada sem novo segredo persistido; lock tardio sempre mantém Locked. |

Cancelamento antes de PublishCreate: nenhum cofre final; candidato pode ficar órfão cifrado se falha de I/O, sem nome final/registro. Após publicação antes de resposta/crash: R já havia sido confirmada; detectar diretório selecionado, autenticar novamente, reconciliar; não recriar ou regenerar chave automaticamente. Se a R for perdida posteriormente, senha vigente pode autorizar regeneração de R; não tentar recuperar texto da R antiga. Se nenhuma credencial válida existir, não há bypass. O contrato A CreateVault deverá refletir preparação/guarda/commit, afastando sucesso antes da confirmação. G WF-02 deve mover guarda antes do efetivo commit; progresso inicial significa “Preparando cofre”, não “cofre criado”.

**Regeneração de R:** aprovar como operação administrativa curta em Foundation (não rotação de RK): sessão fechada a novas mutações, reautenticação por senha vigente ou fluxo de recuperação válido; gerar R nova e confirmar antes de alterar envelope R; cancelar antes do commit mantém R anterior. Se commit incerto, não presumir que antiga/nova funciona, reconciliar com credenciais válidas. Regenerar após senha perdida só depois de RecoverAccess confirmado e nova autenticação. Não persistir passo intermediário.

**RecoverAccess:** uma requisição de vida curta com R e nova senha (e confirmação local de intenção), sem sessão de leitura geral, verifica envelope/MAC e banco, reencapsula P; após sucesso encerra todos os recursos e retorna Locked. Alternativa em duas telas pode coletar R sem validá-la até submissão final, ou usar capacidade exclusiva temporária de validação que expira e não dá leitura; preferir submissão única. Alterar senha normal exige reautenticação com senha atual; depois de sucesso encerrar sessão e exigir nova senha (alinha G texto §9). Não alterar R ao trocar senha salvo pedido explícito, nem declarar revogação de histórico.

## 5. Sessões, concorrência, bloqueio e erros

### 5.1 Autoridade e recursos

Aceitar uma instância por usuário Windows (mutex/guard SID a validar), uma sessão de cofre por processo, lease físico exclusivo mantido enquanto cofre aberto mesmo em Locked. Lease contém apenas referência/handle ao recurso e identidade física, **nenhuma conexão, chave ou snapshot privado** no estado bloqueado. Guard de instância separa processos cooperantes; lease não é proteção contra terceiros hostis. Usar ID do volume + file ID e handles, não string de path ou VaultId isolado. Validar reparse points, alias, hardlinks e TOCTOU; negar rede/UNC, junctions não suportadas e volumes ativos não homologados. Não apagar marcador para forçar desbloqueio. Lock liberado pelo SO após término, mas journal e metadados precisam de reconciliação. A §6.4 e S §5.2 alinhados com retenção de lease.

Grafo confirmado: storage e recovery coordenam em único worker proprietário de recursos de banco; Core coordena autorizações e vida da sessão; recovery não abre conexão concorrente no banco ativo. App compõe portas e integra sinais Windows. Sem exigir Send/Sync de conexão; trabalho de crypto/I/O fora da thread Iced, com uma operação sensível ativa, até oito comandos não secretos pendentes (proposta A), sem fila de senhas. Uma operação de backup/verificação exclusiva por vez. Sinal prioritário de bloqueio, close, shutdown e suspensão não pode ser bloqueado pela fila normal.

Distinguir quatro identidades:
- VaultId estável no disco; identidade lógica, não prova de autenticidade.
- SessionRef + epoch monotônico no processo; revogável mesmo com callback em curso.
- CommandId opaco, escopo e terminal corrente; duplicado no mesmo processo não reaplica efeito quando terminal conhecido.
- Revisão persistida/esperada e geração visual local: propósito diferente; nunca comparar uma com a outra. UI valida origem, sessão, epoch, revisão de evento e rota para payload protegido; eventos de revogação são prioritários independentemente da rota.

### 5.2 Política integrada de lock

Proposta: cinco minutos de inatividade **humana válida dentro da aplicação**, contados monotonicamente; não renovar por backup, renderização, KDF ou mensagens de background. Bloquear manualmente, trocar cofre, Windows session lock/logoff, suspend/hibernate, fechar/encerrar. Minimizar/perder foco não reinicia timer; sem lock imediato por foco perdido no padrão, salvo regra futura. Resume começa protegido e exige nova autenticação; entrega de eventos Windows é best effort. Timer de guarda de credencial e operações de recuperação também expira, inclusive estados transitórios.

| Fase no pedido prioritário | Ação no worker | Estado esperado |
|---|---|---|
| KDF/Unlocking | Invalidar epoch; sinalizar cancel; se biblioteca não permite interrupção, terminar chamada e descartar resultado/chave, nunca abrir sessão | Locking até fim real; Locked quando lease sem recursos sensíveis. |
| Formulário/guarda de R | Invalidar capacidade, limpar buffers/revelação; cancelar candidato antes de commit | NoVault ou Locked conforme existência final; RecoveryRequired se estado incerto. |
| Mutação antes do commit | Cancelamento cooperativo, rollback confirmado, cancelar pendentes | Locked após fim de conexão/chaves. |
| Commit em progresso | Não matar thread nem arrancar chave durante commit; registrar resultado terminal real | Locking; Locked após conclusão e descarte; se resultado incerto, RecoveryRequired. |
| Snapshot/backup em staging | Abortar em ponto seguro, fechar handles, não publicar parcial; se publicação começou, concluir/reconciliar; sem sucesso fictício | Locked quando recursos encerrados; novo backup pode existir se commit venceu. |
| Verificação/restore/recuperação | Revogar autorização e impedir acesso; cancelar antes de publicação; se fase irreversível em curso, aguardar/reconciliar | Sem sessão protegida; Locked/NoVault ou RecoveryRequired. |
| Falha de fechamento | Negar acesso, manter lease se seguro, retry controlado; não abrir B | LockUnconfirmed/RecoveryRequired, não Locked. |

Em todas as fases, 03 fecha barreira visual imediatamente, limpa snapshot/formulários/previews/modais/árvore de acessibilidade e invalida geração; 01 revoga comandos e cancela pendentes; 02 conclui a liberação real. Meta proposta: p95 até 100 ms para feedback/ocultação na UI desde recebimento do evento; prazo de 5 s é orçamento inicial de tentativa de drenagem, **não certificado de bloqueio**. Após exceder, exibir aviso e permitir espera/retry/encerramento seguro controlado, sem liberar lease prematuramente. Desligamento abrupto: não depender de callback final, reabrir com checagem e autenticação, não auto-unlock.

Terminal integrado: Success, Rejected, CancelledBeforeCommit, OutcomeUnknown, com códigos e fase tipados. CancelRequested não é terminal; resultado conhecido de commit é sucesso mesmo com UI revogada, mas não pode reexibir dados. Após OutcomeUnknown bloquear mutações/repetições até reconcile autenticado; não prometer exactly-once entre processos. Diferenciar falha comum de backup (normalmente sessão continua se DB íntegro) de falha de segurança/DB (revogar). Nenhum segredo em erros brutos SQL/Win32. Mensagem genérica CredentialRejectedOrIntegrityUnknown antes de autenticação; após envelope/MAC válidos é possível classificar IntegrityFailed sem inferir que senha falhou. Header inválido por versão/tamanho pode receber UnsupportedFormat/InvalidFormat estrutural sem afirmar autenticidade. Mídia ausente/ocupada/disco cheio são categorias de I/O comprováveis; não incrementar contador de senha em I/O.

## 6. Simplificação do formato físico e de gerações

### 6.1 Alternativas

| Modelo | Benefício | Risco/custo | Parecer |
|---|---|---|---|
| S R01: active.meta + generations/ + ponteiro físico + recovery-pending | Permite swap de bancos, rotação raiz e restauro in-place | Protocolo próprio de múltiplos arquivos, estados de crash, limpeza de gerações, risco de fallback a credenciais antigas, espaço e UX | Adiar mecanismo geral. |
| Diretório com banco fixo + cabeçalho autenticado único + staging final | Adequado a criação, unlock, rewrap, transações, backup, restauração separada | Requer commit recuperável de cabeçalho e criação de diretório; não oferece swap de banco ativo | **Preferir para Foundation.** |
| Arquivo único prefixado + VFS customizado | Aparência simples | Complexidade de codec/offset, journals e recuperação fora do padrão; mais risco do que diretório | Rejeitar Foundation. |
| Banco em claro dentro de contêiner criptografado extraído ao abrir | Formato aparente único | Escreve plaintext temporário, viola MA-DEC-004 e artefatos | Rejeitar. |

### 6.2 Layout mínimo proposto

```text
<nome-tecnico>.myanother/
  vault.meta          # cabeçalho versionado, slots P/R e MAC
  vault.db            # SQLCipher, ID lógico + ID de geração de chave no interior
  vault.lock          # recurso de exclusão; só marcador não é lock
  vault.db-journal    # transitório gerenciado pelo motor
  .pending/           # somente artefatos de operação controlada, cifrados
```

Não fixar extensão como aprovada. O diretório é unidade de cofre; não abrir vault.db isoladamente; UI seleciona pasta/arquivo de manifesto via seletor nativo conforme 03. Nome técnico opaco por padrão; nome amigável privado no DB. Mantêm-se VaultId e **KeyGenerationId** autenticados no header/banco, versão do formato, perfil SQLCipher, schema lógico e revisão de cabeçalho independente; não precisa PhysicalGenerationId nem seleção de diretório múltiplo ativo. Se snapshot histórico preserva esses IDs, representa a mesma linhagem, não cofre independente. Header contém apenas dados técnicos não confiáveis até verificação, KDF/salts/nonces/slots/versões; MAC sobre encoding canônico completo, AAD de slot vincula tipo, VaultId, KeyGenerationId, parâmetros e revisão. Alteração de senha/R não toca banco; autenticação antes de acessar qualquer dado protegido. HKDF subchaves distintas continuam necessárias; SQLCipher cifra banco uma vez. Não persistir segredo bruto ou nome interno fora do banco.

Cofre ativo: NTFS local; portabilidade entre computadores Windows por backup completo autenticado e credencial válida, sem DPAPI/dependência do SID original. Para mover manualmente diretório, deve estar fechado, sem journal quente ou operação pendente; recomende preferencialmente backup/restauração. Não declarar que copiar vault.db isolado constitui backup; não aceitar backup como DB ativo. Mídia removível destinada ao backup somente após verificar filesystem, capacidade, comportamento de flush e desconexão; não exigir NTFS para toda mídia se outro FS for homologado com garantias suficientes. Nenhuma atomicidade cross-volume: staging no volume final; arquivos cifrados em qualquer artefato transitório.

### 6.3 Commit mínimo obrigatório

**Criação/restauração separada:** novo diretório exclusivo no mesmo volume do destino final; escrever banco/cabeçalho cifrados; validar e encerrar conexão; flush em arquivos; publicar diretório sem sobrescrever; reabrir/verificar destino (com credencial/capacidade efêmera da operação) antes de reportar sucesso. Se resultado incerto, preservar staging e origem, reconciliar de forma autenticada. Não prometer atomicidade de hardware universal.

**Rewrap P/R:** somente alterar vault.meta, após obter RK legitimamente da credencial atual; manter banco e ID de chave estáveis. Novo salt/nonce e revisão do slot/cabeçalho; recalcular MAC com K-header. Escrever candidato no mesmo volume, validar envelope, MAC e banco associado; gravar/flush, substituir único arquivo com mecanismo Windows testado (ReplaceFileW com cópia anterior temporária quando aplicável), verificar arquivo selecionado. ReplaceFileW não prova durabilidade por si; sua flag WRITE_THROUGH não é suportada [E2]. Falha durante publicação pode deixar diferentes nomes/arquivos, requer matriz de crash e verificação de identidade/MAC; não procurar automaticamente senha antiga se a nova falhar. Cópia de cabeçalho anterior, se necessária ao protocolo, isolada, só para recuperação explícita, com retenção curta após confirmação; não guardar indefinidamente; não prometer eliminação física de SSD. Se revisão/estado for incerto, impedir escritas e avaliar original/candidato com credenciais apropriadas, sem overwrite arbitrário. **Não é preciso gerenciador de gerações de todo o banco para isso.**

**Schema:** versão explícita e compatibilidade; em V1 sem legado funcional pré-existente, não implementar importadores/codec migration genéricos. Para migração de schema suportada: backup prévio verificado, transação SQL única quando viável, schema version atualizada na mesma transação e checagem pós-commit; se requer alteração não transacional/codec, rejeitar e encaminhar tarefa futura com protocolo específico. Não abrir formato superior por fallback. Se migração falhar antes de commit, rollback; se integridade ou commit incerto, preservar original/backup e restaurar em novo local. Foundation valida estratégia com fixture sintética mesmo se não houver versão anterior de produto.

**Journal:** DELETE + synchronous FULL (EXTRA a comparar); temp_store MEMORY e configuração de build validadas, foreign_keys ON, HMAC ativo. SQLite oferece atomicidade interna condicionada às premissas de I/O; não confundir com publicação externa de diretório [E3]. SQLCipher protege páginas de journal/WAL mas outros temporários exigem atenção [E4]. Adiar WAL/backup quente enquanto não houver necessidade medida; nunca desligar rollback journal ou HMAC para simplificar. Gate do codec no executável release antes de criar/abrir permanece.

## 7. Backup e recuperação integrados

### 7.1 O que permanece obrigatório na Foundation

- Backup manual e automático condicionado à sessão, histórico, autenticação/verificação completa, restauração em novo destino e recuperação offline de acesso por R.
- Arquivo único versionado com tamanho delimitado, header do snapshot, bytes do banco SQLCipher consistente e MAC de todo o snapshot derivado de RK por domínio de backup e backup_id. Header de credenciais é histórico; não persistir conteúdo, nomes privados ou credenciais em claro.
- Snapshot frio controlado: worker exclusivo pausa mutações, confirma transações, encerra conexão/handles, assegura estado consistente do journal, copia apenas banco cifrado autossuficiente e header correspondente. Não copiar arquivo ativo nem apagar hot journal manualmente. Reabrir o cofre se epoch ainda autorizado, ou manter encerrado após lock. Verificar snapshot com MAC completo, codec e checagem de páginas/estrutura SQL; reabrir/validar o destino, não apenas tamanho/checksum. Mantém K-backup/K-header e recursos mínimos enquanto necessários à operação, não RK se já dispensável. Cancelamento por fase e destinação externa testada.
- Publicar apenas após verificação completa; nome temporário exclusivo no volume de destino, flush e reabertura, sem sobrescrever anterior. Backup histórico só contém itens gerenciados concluídos; arquivo parcial não pode ser rotulado como válido. Qualquer erro incerto de publicação demanda reconciliação, não apagar a última cópia.
- Backup autom.: 24h após último sucesso verificado, uma execução atrasada ao próximo desbloqueio elegível, sem senha residente para agenda, serviço auxiliar ou wake-up; atraso/sem mídia/sem espaço é estado informativo, não garantia RPO 24h. Último estado e configuração dentro do cofre; nada de histórico privado na tela pública.
- Retenção candidata 7 diários + 4 semanais ISO + 3 mensais por união de IDs verificados em UTC; preservar último válido, manual e pré-migração protegidos por padrão. Poda após novo sucesso, jamais depender de nome/mtime não autenticado ou excluir arquivos desconhecidos. Usar registro/manifesto autenticado; se não é possível verificar autoridade sobre backup antigo, não podar automaticamente. Espaço/relógio incerto → preservar e informar. Configuração detalhada permanece protegida.
- Verificação por credencial do snapshot (senha/R). Para verificar backup de mesma KeyGenerationId durante sessão com autoridade correspondente, pode usar subchave/handle interno e verificar MAC/header/banco sem pedir segredo repetidamente, se contrato autorizar; não usar isso para redefinir implicitamente credenciais do backup. Para outra geração ou sem sessão, exigir credencial histórica válida. Sem prova de chave, só inspeção estrutural explicitamente rotulada.

### 7.2 Restauração reduzida e credenciais históricas

| Questão | Parecer integrado |
|---|---|
| Destino | **Somente diretório novo/vazio, sem overwrite**. Original preservado, mesmo se corrompido ou inacessível. Sem substituição do conjunto ativo na Foundation. |
| Identidade | Mesmo VaultId e KeyGenerationId do snapshot, mesma linhagem. Detectar cópias conhecidas e não abrir como cofres independentes; ao registrar referência, explicitar qual substitui referência antiga (não arquivos). Não é clone. Cópias externas desconectadas podem divergir; app não garante descoberta global. |
| Credenciais | Restaurar bytes autenticados do snapshot com seus envelopes históricos. Usuário informa senha ou R válida daquele backup, não necessariamente atual. Confirmar expressamente que credenciais daquela data voltam a valer **na cópia**. Não reativar silenciosamente, não mudar original. |
| Pós-restauro | Cópia publicada em Locked; nova autenticação. Alterar senha ou recuperar acesso pela R válida mediante rewrap na cópia, se desejado. Backup novo após confirmação de credencial. Regenerar R por operação própria e confirmar guarda. |
| Revogação | Rewrap não troca RK. Quem obteve antiga RK ou cabeçalho antigo e credencial pode potencialmente acessar banco da mesma geração. Operação não é solução para compromisso da raiz; janela de versões históricas permanece. |
| Independência | Criar outro cofre gera RK/ID independentes. Clone com novo ID/RK, exportação autenticada e rotação real de raiz ficam para tarefa futura; não oferecer “duplicar cofre seguro” no UI. |

Esta é **mudança explícita em relação à preferência S R01** de novo RK e novas credenciais no restore. Mantém a proteção da cópia e verifica integridade, mas não acrescenta isolamento criptográfico entre snapshots históricos. A alternativa de recriptografar toda restauração aumenta complexidade/risco de implementação e já exige a tecnologia de rotação que se pretende adiar. Se 00 exigir que toda restauração revogue raízes anteriores ou crie cofre independente, a simplificação é insuficiente: manter tarefa adicional de export/clone/rotação, com testes e autorização específica, bloqueando o fluxo correspondente até validação. Não vender preservação de credenciais como revogação. As duas credenciais válidas do snapshot são autoridade; perder ambas pode impedir recuperação definitiva. R sem backup não recupera disco destruído.

**Fluxo proposto para A PlanRestore/ApplyRestore e G WF-10:** selecionar arquivo → inspeção estrutural → autenticar e verificar MAC/DB → escolher novo destino e confirmar data + credenciais históricas → staging no volume final → revalidar fonte/identidade (handle preservado ou hash autenticado, sem janela TOCTOU) → publicar sem overwrite → revalidar → Locked. Plano efêmero vinculado a fonte/destino, revisão/identidade, operação e prazo, revogável no lock/suspend/timeout; não guarda senha em DTO. Se etapa de confirmação longa exigir manter chave/capacidade, impor mesma barreira/expiração; preferir confirmação do destino antes da submissão final e worker único. Não reutilizar plano depois de mudança do arquivo ou expiração. Fonte original, cofre original e backup permanecem intactos.

### 7.3 Rotação e migração: o que se adia

Adiar rotação integral de RK/K-db, rekey in-place, substituição de diretório de cofre existente, duplicação independente, migração de codec/perfis arbitrários, backup quente e operação automática enquanto cofre fechado. Manter como riscos de segurança explícitos, não remover formatos/versionamento que permitam evolução. Em suspeita de compromisso de RK, parar de utilizar o cofre para novos dados sensíveis, preservar backups seguros e aguardar procedimento de migração/rotação validado; não orientar que trocar senha resolve. Regenerar R e redefinir senha continuam requisitos de manutenção, mas afetam envelopes ativos e não cópias históricas. Sem produto funcional nem dados reais nesta fase.

## 8. Dependências, licenças e distribuição Windows

| Tema | Compatibilidade e resolução |
|---|---|
| Rust workspace | Manter edição 2024/resolver 3 e grafo aprovado conceitualmente. Toolchain pontual de A (1.100.1) ou versão suportada alternativa após confirmação; não assumir instalada. |
| MSRV | A propõe 1.88 por Iced, mas rusqlite 0.43.0 declara 1.89 [E5]; se versão candidata persistir, piso ≥1.89, dependências transitivas podem elevar mais. Preferir inicialmente declarar apenas toolchain de release homologada como piso, evitando promessa de MSRV menor não testado. |
| Codec | SQLCipher Community 4.x via rusqlite, candidato bundled-sqlcipher-vendored-openssl; conferir features reais, defaults, link único de libsqlite3-sys e versão de SQLCipher/SQLite/OpenSSL efetiva. Nunca aceitar SQLite puro como fallback de criação/abertura. |
| Criptografia Rust | Argon2id, XChaCha20-Poly1305, HKDF/HMAC-SHA256, CSPRNG e zeroize, versões já pesquisadas em S mas pins ainda pendentes. Minimizar crates/feature-set; não criar primitivas próprias. |
| Licença | Apache-2.0 do produto candidata comum; rusqlite MIT, SQLCipher Community BSD-3-Clause, OpenSSL desde 3.0 Apache-2.0 (confirmar versão suportada), RustCrypto usualmente dual MIT/Apache-2.0 conforme release. Revisar notices, código C vendorizado, dependências de Iced, fontes/ícones (Segoe UI do sistema; Lucide se aprovado), licenças de redistribuição nativas. Licença de pacote não prova licença de todas as dependências. |
| Windows | Alvo inicial Win11 x64 suportado, MSVC/Windows SDK. ZIP portátil como distribuição candidata (A §3.2), sem SDK/Rust/OpenSSL manual no runtime. Preferências públicas em LocalAppData, não junto ao executável por padrão. Sem admin obrigatório; sem downloads ou serviços. |
| Segurança cadeia | Cargo.lock, toolchain pin, fontes/checksums, SBOM Rust/C/assets, revisão de advisories, builds locked/offline pós-resolução autorizada, DLL load seguro (não resolver bibliotecas a partir de diretório de cofre), registros de ABI/runtime e codec real em release. |
| Teste de portabilidade | VM Windows suportada limpa, sem toolchain/rede, conta padrão, renderer e acessibilidade, KDF/backup/restore offline, cópia transferida por mídia homologada. Política de assinatura/SmartScreen a decidir; não contornar políticas Windows. |

Não é necessário escolher SQLx + runtime adicional por hábito. Um worker dedicado e rusqlite síncrono evitam dois runtimes e reduzem superfície; 01/03 validam integração de Task Iced sem bloqueio. Validar build C/MSVC e pré-requisitos do OpenSSL vendorizado em tarefa autorizada; não fixar versão do provedor sem suporte de combinação. Rejeitar features de extensão/trace que não sejam necessárias, avaliar código efetivamente compilado, SBOM e cadeia de distribuição antes de publicação. Nenhuma licença foi aprovada nesta revisão.

## 9. Revisão individual SEC-P01–SEC-P12

Legenda: **MANTER** = recomendação da R01 permanece, não aprovação; **MODIFICAR** = proposta de substituição/ajuste nesta revisão; **ADIAR** = mover total ou parte de funcionalidade à tarefa futura com risco declarado. Cada linha requer decisão da Direção. Nenhuma das 12 é retirada silenciosamente.

| ID | Parecer | Texto recomendado para resolução integrada | Dependência / condição |
|---|---|---|---|
| SEC-P01 | **MODIFICAR** | Manter SQLCipher/rusqlite Community vendorizado como candidato; harmonizar toolchain com A, corrigir MSRV provisório (rusqlite 0.43.0 ≥1.89), Win11 x64, codec fail closed e build offline. | MA-A01/02, GUI-P05; provar features, C provider e VM. |
| SEC-P02 | **MANTER** | Apache-2.0 candidata, revisão integral de transitivas e assets/SBOM/notices; decisão final 00. | MA-A08, GUI-P12; auditoria de licença antes de distribuição. |
| SEC-P03 | **MANTER** | RK 256 bits aleatória por cofre/geração, HKDF com labels, Argon2id P, R independente, AEAD de slots e MAC de header/snapshot. SQLCipher raw key derivada, sem criptografia redundante de dados. | Perfil/encoding e CSPRNG a finalizar; não testar com credenciais reais. |
| SEC-P04 | **MANTER** | Candidato Argon2id 64 MiB/t=3/p=4, salt 16 B, piso/teto e calibração R01; senha mínimo 12 escalares Unicode e max 1024 bytes candidato, UTF-8 sem normalização/truncamento, UI sem segredo em fila. | MA-A09, GUI-P07; p95 e RAM medidos, política aprovada, não reduzir piso silenciosamente. |
| SEC-P05 | **MODIFICAR** | R Base32 aleatória independente, apresentação local controlada **exceção explícita**, confirmação antes de publicação; recuperar senha e regenerar R por rewrap com reautenticação, Locked após troca. | INT-02/03/04/12; **ADIAR subitem rotação completa de RK/rekey** a tarefa específica. |
| SEC-P06 | **MODIFICAR** | Diretório .myanother com vault.meta/vault.db fixos e staging, formatos versionados, limites e visibilidade técnica; arquivo backup único; manter ID lógico e KeyGenerationId. | INT-09; nomes/extensões, bytes/limites e seletor a aprovar. |
| SEC-P07 | **MODIFICAR** | DELETE/FULL, temp em memória, NTFS local, worker único; criação/restore em destino exclusivo e replace recuperável de header; migração schema transacional com backup; **adiar gerenciador genérico de gerações físicas e WAL**. | MA-A07/11; testes de replace/flush, lock e recovery-required. |
| SEC-P08 | **MODIFICAR** | 5 min proposto, lease retido enquanto aberto mesmo Locked sem chave, instância por SID, um cofre por processo, prioridade de lock; 5 s só prazo de drenagem; cancelamento e epoch explícitos. | MA-A06/07, GUI-P06/13/14; validação Win32/worker. |
| SEC-P09 | **MANTER** | 24h somente desbloqueado e elegível, 7/4/3 UTC por união de IDs, preservar último válido e manual/pré-migração; destino externo offline; status privado. | MA-A10, GUI-P08; política de poda autenticada, mídia/disco. |
| SEC-P10 | **MODIFICAR** | Restaurar em novo destino mesma linhagem, credenciais históricas explicitamente confirmadas; Locked pós-restore; rewrap opcional posteriormente. **Adiar** in-place, clone independente e nova raiz automática no restore. | INT-10; aceitar risco residual de mesma RK histórica; se Direção exigir isolamento de clone, abrir tarefa específica. |
| SEC-P11 | **MODIFICAR** | Sem catálogo persistido por padrão, alias/referência opt-in explicitamente públicos; nome interno e workspace só autenticado; título genérico, seletor sem logs. | MA-A05, GUI-P02; não prometer ocultar metadados do SO. |
| SEC-P12 | **MANTER** | Aceitar explicitamente limites de SO comprometido, rollback válido, exclusão externa, memória/SSD, falha de mídia e revogação histórica. Gates conjuntos e revisão de segurança antes de dados reais. | MA-A12; atualizar matriz com casos desta revisão; nenhuma homologação funcional agora. |

Resumo: **5 manter integralmente (P02, P03, P04, P09, P12); 7 modificar (P01, P05, P06, P07, P08, P10, P11); 0 adiar integralmente; subitens explicitamente adiados em P05/P07/P10.** O adiamento de subitens não suprime proteção fundamental e requer aceitação explícita.

### 9.1 Decisões complementares para 00

| ID | Decisão adicional / recomendação | Relacionamento |
|---|---|---|
| IR-01 | Aprovar exceção controlada de R na cerimônia, transferência única auditada, preparo/guarda antes de publicação e Locked pós-criação | P05, MA-A09/11, GUI-P07 |
| IR-02 | Aprovar um lease mantido Locked, estado de confirmação, epoch e orçamento de lock sem falso sucesso | P08, MA-A06/07/11, GUI-P06/13 |
| IR-03 | Aprovar layout mínimo e escopo de publicação somente em destino novo, rewrap de header; adiar swap de banco/rotação raiz/clone | P06/07/10 |
| IR-04 | Aprovar recuperação/restauração em mesma linhagem com credenciais históricas, esclarecimento de risco e regeneração R | P05/10, MA-A10, GUI-P09/11 |
| IR-05 | Aprovar workspace inicial “Principal” candidato, sem exclusão na Foundation, sem catálogo persistido padrão | MA-A03/04/05, GUI-P02/10, P11 |
| IR-06 | Aprovar alvo Win11 x64, estratégia de MSRV/toolchain, auditoria de dependências e gates antes de dados reais | P01/02/12, MA-A01/02/08/12, GUI-P05/12 |

## 10. Riscos remanescentes e mitigação

| Risco | Prioridade | Mitigação e critério de aceite |
|---|---|---|
| Exposição por widget Iced/clones/IME/UIA | Alta | Experimento autorizado com fixture e inspeção das APIs/fluxo; não adotar payload secreto Clone/Debug; redigir threat model residual; falha de manuseio crítico impede integração. |
| Perda de R antes de publicação ou confirmação ilusória | Alta | Cerimônia em duas fases; crash após guarda e antes de resposta; autenticar após reiniciar; não publicar sem confirmação. |
| Replace de header interrompido | Alta | Protocolo mínimo de commit + testes em NTFS; preservar cópia/candidato quando incerto; não reabrir com credencial antiga implicitamente. |
| Antiga RK/cabeçalho expõe banco de mesma geração | Alta residual | Avisos e rotação futura; rewrap não revoga material copiado. Sem promessa de recuperação de compromisso da raiz nesta versão; revisão de risco antes de dados reais. |
| Rollback autenticado de cofre ou backup | Residual | Não alegar antirollback total; revisão e avisos locais quando houver evidência; restauração deliberada, origem preservada. |
| Backup inconsistente ou poda destrutiva | Alta | Snapshot frio, MAC de todo arquivo, integridade SQL, destino exclusivo, retenção fail safe. |
| Falha de lock/suspensão ou callback atrasado | Alta | Barreira imediata, revogação e lease, terminal real, testes de corrida em Windows; não liberar B enquanto A incerto. |
| Confusão de duas cópias mesma linhagem | Alta | Dedupe de referências conhecidas, aviso de identidade e escolha consciente, nenhuma sessão concorrente; sem clone. |
| Codec ausente, DLL errada, versão vulnerável | Alta | Gates em release, uma biblioteca nativa, SBOM, advisories, VM limpa. |
| Malware/admin/SSD/dump/pagefile | Residual | Defesa em profundidade, zeroize best effort, ACL/BitLocker recomendáveis, política de proteção local; nenhum software offline garante recuperação/segurança absoluta. |

## 11. Ajustes à matriz de testes — futuros, não executados

Preservar S S01–S22, A §7 e G GUI-T01–30, adequando fixtures aos itens adiados. IDs abaixo são complementares, não resultados. Só executar mediante autorização futura de implementação/validação, com dados sintéticos e evidência Windows.

| ID | Ensaio integrado | Critério objetivo / responsável |
|---|---|---|
| IR-T01 | Auditar caminho de senha e R, mensagens Clone/Debug, submit, cancelamento, UIA, clipboard, logs | Nenhum payload secreto em DTO/evento/log/cache genérico; credencial consumível uma vez; campos limpos nas rotas; documentar buffers/cópias inevitáveis; 01/02/03. |
| IR-T02 | Criação, guarda, reentrada errada, abandono, lock/suspend, crash entre etapas (≥10 por checkpoint) | Nenhum destino final sem guarda confirmada; publicação completa ou estado recuperável explícito, nenhum plaintext; cofre confirmado abre com credenciais válidas; 02/03. |
| IR-T03 | Rewrap P/R, R incorreta, cancelamento e falha de flush/replace (≥10 por checkpoint) | Banco/identidade inalterados em rewrap; header ativo anterior ou novo validável, caso incerto sem mutações; nenhuma fallback silenciosa; reautenticação pós-sucesso. 02/01. |
| IR-T04 | Lock durante KDF, backup, restore, senha, commit e fila cheia | 0 reaberturas por resultado atrasado; UI protegida primeira renderização após evento (p95 ≤100ms proposto), Locked só após fechamento real; lease sem chaves permanece; 01/02/03. |
| IR-T05 | Instância dupla, usuários, aliases, junctions, arquivos movidos/desconectados | Só um writer cooperante por identidade física; paths não suportados recusados; nenhuma abertura simultânea conhecida de cópias mesma linhagem; 02/01. |
| IR-T06 | Restore novo destino com histórico antigo, senha atual incompatível, R histórica, conflito de arquivo e crash | Original/backup hashes preservados; sem overwrite; credencial do snapshot exigida, mesma linhagem identificada; sem falso sucesso ou novo cofre independente; 02/01/03. |
| IR-T07 | Backup frio sob mutações, cancelamento, journal quente e mídia removida | Snapshot corresponde a estado transacional completo; não copiar DB aberto incoerente; 0 parciais válidos; MAC e SQL checados; último backup anterior permanece. 02. |
| IR-T08 | Política automática/poda com app fechado, clock rollback, cofre bloqueado e credencial antiga | Nenhum auto-unlock; apenas uma execução vencida; preservar manuais/pré-migração/último válido e arquivos não reconhecidos; nunca podar com autoridade incerta. 02/01. |
| IR-T09 | Metadados bloqueados e catálogo opt-in | Sem nomes/workspaces privados no título, UI, logs, preferências públicas; remover referência não altera arquivo; alias público deliberado; 01/03. |
| IR-T10 | Formato fixture truncado, limite KDF, versões desconhecidas, adulteração envelope e troca de DBs | Sem alocação ilimitada, sessão indevida, banco vazio ou erro oracular; rejeição antes de derivação quando estruturalmente inválido; 02. |
| IR-T11 | Build release Win11 x64 VM limpa sem rede, codec/provedor/versions/features | cipher_version/profile/HMAC/temp confirmados; SQLite comum não lê fixture; ausência de codec impede criação/abertura; pacote/avisos rastreáveis; 01/02/03. |
| IR-T12 | Migração schema fixture em transação com backup prévio e falhas injetadas | Schema antigo ou novo íntegro; backup válido preservado; formato externo não suportado recusado; sem rekey/downgrade automático; 02. |
| IR-T13 | Senha/R após troca e histórico da mesma raiz | Provar nova credencial ativa e antiga rejeitada pela aplicação no header novo; demonstrar que header histórico com mesma raiz permanece risco; mensagens não prometem revogação; 02/03. |
| IR-T14 | Reconciliação de terminal perdido/duplicado e falha de fechamento | Sem reaplicar mutação por timeout; sem acesso a B até A fechada; UI não confunde CancelRequested com Cancelled/Locked; 01/02/03. |

Benchmark: conservar metas provisórias S §3.2 (KDF p95 250–750 ms, unlock p95 ≤2s em fixture 100 MiB, backup/verificação p95 ≤20s em SSD local) como critérios de medição candidatos, não garantias. Ajustar orçamento após testes da estratégia de snapshot frio, incluindo impacto da pausa de escrita e capacidade de disco. Não reduzir parâmetros abaixo de piso para atingir latência. RFC 9106 fundamenta o perfil de memória restrita 64 MiB/t=3 [E6]. Registrar p50/p95, RAM, I/O, codec efetivo, Win11 build, hardware, faults e bytes temporários. Testes S09/S17/S20 de rotações/substituições complexas devem distinguir casos suportados de itens adiados; não alegar que foram implementados ou validados. As metas do GUI-T12/T17 são independentes da latência de commit/KDF.

## 12. Handoff de contratos aos departamentos

### 12.1 Para 01 — Core & Architecture

1. Grafo A §2 confirmado conceitualmente. Core detém autoridade de sessão, 02 recursos e segredo; recovery acessa snapshot via porta/capacidade restrita, não abre banco concorrente.
2. Responder com contrato de PrepareCreate/AwaitRecoveryConfirmation/Publish, revogação e Locked pós-publicação; uma operação RecoveryRegenerate e RecoverAccess exclusiva, não exposição de chave em DTO. Definir segredo consumível uma vez e ponte com Iced sem tipos concretos na porta.
3. Fixar estados/terminal e diferenças SessionRef/epoch/CommandId/revision; cache terminal sanitizado, OutcomeUnknown sem retry silencioso; lease Locked retenção aprovada.
4. Atualizar proposta nível de domínio (somente após 00): workspace inicial, exclusão adiada, catálogo opt-in; RestoreSameLineageToNewLocation, não Clone ou ReplaceExisting por padrão; plano vinculado à identidade/expiração.
5. Harmonizar MSRV e release toolchain, versões e gates; licença do produto ainda decisão 00. Autorizações MA-FND-005–010 continuam independentes.

### 12.2 Para 03 — GUI & User Experience

1. Mover guarda R de WF-02 para fase antes de commit efetivo. Indicar “Preparando cofre”, não created; apresentação controlada de R exige aprovação IR-01, confirmação de guarda e limpeza após qualquer saída. Sem segredo em mensagens clonáveis/Debug; testar Iced widget/IME/UIA e acessibilidade.
2. WF-06: ocultação imediata em todas as fases (inclusive KDF e restauração), LockUnconfirmed e OutcomeUnknown distintos, sem nova sessão até fechamento confirmado; 5 s não é timeout de segurança.
3. WF-10: retirar compromisso de substituir alvo ou clone independente nesta versão; “Restaurar em novo local” e “mesma linhagem”; avisar credenciais históricas, nova senha atual não necessariamente abre o backup; confirmação data/destino, após sucesso Locked.
4. WF-09: não marcar arquivo parcial como backup criado/gerenciado; separar inspeção estrutural de verificação autenticada; mostrar atraso do automático somente no contexto autorizado, sem prometer 24h garantidas.
5. WF-11: uma submissão de R + nova senha (ou capacidade efêmera aprovada), sem sessão de leitura; depois Locked; informar regeneração R em ação própria, sem prometer revelar R antiga.
6. WF-01/05: biblioteca inicial sem catálogo persistido padrão; opt-in de alias público e referências; workspace “Principal” se decisão aprovada; sem exclusão no Foundation. Evitar placeholders de funções adiadas.

### 12.3 Para 00 — General Direction

Recomenda-se ratificar IR-01–IR-06 e os doze SEC-P revisados, encaminhar ajustes contratuais a 01/03 e aprovar uma baseline integrada somente após concordância sobre os bloqueadores. Em particular, decidir se aceitar restauração mesma linhagem com credenciais históricas e adiar rotação real de RK; se não aceitar, abrir especificação adicional para exportação/recriptografia/clone antes da implementação correspondente. Definir gate de compatibilidade do canal secreto Iced e do commit físico Windows; não confundir parecer documental com autorização de instalação, build ou produção.

Arquivos oficiais que poderão receber atualização **somente após aprovação**: docs/CONTRACTS.md, ARCHITECTURE.md, SECURITY.md, THREAT_MODEL.md, STORAGE_FORMAT.md, RECOVERY.md, DESIGN_SYSTEM.md, VALIDATION.md, DECISIONS.md, TASKS.md e CHANGELOG.md (01/02/03 e 00 em seus limites). Manifests, Cargo.lock/licenças e implementação permanecem fora da ordem atual. Documento entregue é avulso e não substitui as três R01.

## 13. Fontes técnicas consultadas e limites da evidência

Consulta pontual de 09/12/2026; usar as referências completas de S §11 e A/G para demais fundamentos. Documentação não é prova de integração ou auditoria; versões citadas são candidatas. As referências abaixo são fontes para as divergências/recomendações, não licenciamento conclusivo.

| Ref | Fonte / versão | Fundamentação |
|---|---|---|
| E1 | Iced 0.14.0, TextInput: https://docs.rs/iced/latest/iced/widget/text_input/struct.TextInput.html ; https://docs.rs/iced/latest/iced/widget/fn.text_input.html | API de input seguro visual e bound de mensagem clonável; não garante ausência de cópias. |
| E2 | Microsoft Learn, ReplaceFileW (Win32): https://learn.microsoft.com/pt-br/windows/win32/api/winbase/nf-winbase-replacefilew | Substituição, falhas parciais e flag sem suporte; conferir SDK real. |
| E3 | SQLite Atomic Commit: https://www.sqlite.org/atomiccommit.html ; SQLite Backup API: https://sqlite.org/backup.html (docs dinâmicas, já verificadas em S) | Transação interna e premissas de I/O; consistência de snapshots não prova integração do codec. |
| E4 | Zetetic SQLCipher Design e API: https://www.zetetic.net/sqlcipher/design/ ; https://www.zetetic.net/sqlcipher/sqlcipher-api/ (série 4.x candidata; já verificadas em S) | Páginas autenticadas, raw key, temp/journals; provar configuração release. |
| E5 | rusqlite 0.43.0 manifesto: https://docs.rs/crate/rusqlite/latest/source/Cargo.toml.orig ; README: https://docs.rs/crate/rusqlite/latest/source/README.md | Rust-version 1.89.0 declarado; features de SQLCipher. |
| E6 | RFC 9106, setembro/2021, §§4/7.4: https://www.rfc-editor.org/rfc/rfc9106.html | Perfil Argon2id com 64 MiB, t=3, p=4, salt 128 bits. |

Outras bases: RFC 5869 (HKDF), licenças de SQLCipher/OpenSSL/RustCrypto/SQLite3MC, zeroize e documentação de Win32 consultadas na R01 de segurança. Revalidar versão concreta e condições transitivas na fase autorizada; não há prova de build Windows, recuperação após falha real, compatibilidade de UIA ou memória. Não declarar que o produto protege contra ambiente comprometido ou que remover gerações gerais elimina todos os riscos de perda.

## 14. Parecer técnico final

**Favorável à continuidade da revisão MA-FND-004, condicionado às decisões IR-01–IR-06 e à harmonização dos contratos A/S/G.** A recomendação de simplificação é manter as propriedades essenciais de segurança e recuperação, reduzindo mecanismos complexos ainda sem requisito: um banco cifrado fixo por cofre, cabeçalho autenticado substituível, lease exclusivo, backup verificado e restauração somente em destino novo. O canal secreto e a cerimônia de guarda não podem ser simplificados por exposição de chaves, persistência plaintext ou ausência de recuperação. A rotação criptográfica real e substituição in-place ficam explicitamente fora da proposta reduzida; risco residual de cabeçalhos/raízes e backups antigos deve ser aceito pela Direção.

Nenhum documento oficial foi alterado, nenhuma dependência foi instalada, nenhum código funcional ou teste executado. Esta entrega não concede homologação, não inicia MA-FND-005/006/007/008 ou qualquer outra tarefa.

**Estado: revisão integrada entregue — aguardando homologação da Direção Geral.**
