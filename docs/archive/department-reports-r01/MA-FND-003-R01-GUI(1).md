# My Another — MA-FND-003-R01
## 03 — GUI & User Experience — Especificação Foundation

| Campo | Registro |
|---|---|
| ID / revisão | MA-FND-003 / R01 |
| Data | 09/12/2026 |
| Responsável | 03 — GUI & User Experience |
| Base | V0.0.1 Conception → alvo V0.1.0 Foundation |
| Autoridade | 00 — General Direction; aprovação final de Koda |
| Estado | **especificação entregue — aguardando revisão** |
| Natureza | Proposta documental autorizada; sem implementação ou homologação |

## 1. Resumo executivo

Recomenda-se uma aplicação Windows em Rust + Iced com uma janela principal, navegação adaptativa, biblioteca local de cofres, uma sessão de cofre por vez (proposta) e ambiente interno organizado por espaços de trabalho. A interface deve ser uma projeção do estado autoritativo do Core, nunca uma segunda implementação de segurança. O bloqueio deve remover imediatamente a representação de dados sensíveis, inclusive quando o encerramento efetivo da sessão falhar.

O Design System Adaptive separa tokens semânticos de componentes e permite claro, escuro e automático conforme o Windows, com destaque validado por contraste. Midnight e pt-BR são recomendações. Iced 0.14.0 é a versão candidata para validação; não se altera Cargo.toml. Acessibilidade Windows, tratamento de credenciais, eventos de suspensão e tarefas canceláveis são pontos de homologação, não capacidades já demonstradas.

### 1.1 Documentação consultada

Pacote da Direção `My-Another-MA-FND-001-003-R01.zip`, com raiz `My-Another-V0.0.1/` (atualizado em 09/12/2026). Lidos: README.md, AGENTS.md, CHANGELOG.md, CONTRIBUTING.md, SECURITY.md, Cargo.toml, crates/gui/Cargo.toml e os documentos docs/ARCHITECTURE.md, CONTRACTS.md, DECISIONS.md, DESIGN_SYSTEM.md, PRODUCT.md, RECOVERY.md, ROADMAP.md, SECURITY.md, STORAGE_FORMAT.md, TASKS.md, THREAT_MODEL.md, VALIDATION.md e os três prompts em docs/prompts/. A ordem MA-FND-003-PROMPT(1).md recebida coincide em conteúdo com a ordem de GUI do pacote. Os prompts 01/02 fornecem escopo, **não resultados** de seus departamentos. Não se presume acesso às conversas ou entregas em desenvolvimento.

### 1.2 Premissas obrigatórias

| Decisão aprovada | Consequência na interface |
|---|---|
| MA-DEC-001 | Cofres com workspaces internos; workspace não é fronteira criptográfica. |
| MA-DEC-002 | Windows exclusivo; escala e eventos deste sistema. |
| MA-DEC-003 | Senha por cofre; nenhuma conta ou senha geral obrigatória. |
| MA-DEC-004 | Banco criptografado por cofre; GUI sem SQL, formato ou chaves de dados. |
| MA-DEC-005 | Backup manual/automático, histórico, verificação, restauração e chave de recuperação individual. |
| MA-DEC-006 | Open Source; licença exata pendente, sem publicação nesta tarefa. |
| MA-DEC-007 | Adaptive: claro, escuro, automático e destaque personalizável. |
| MA-DEC-008 | Foundation; nenhum módulo funcional de notas, agenda, finanças ou dashboard de produtividade. |
| MA-DEC-009 | Monólito modular Cargo Workspace; app compõe, GUI depende do Core. |

Offline integral, sem servidor, telemetria, plugins externos ou dados reais. Não presumir extensão do cofre, parâmetros de senha, tempo de bloqueio, periodicidade, retenção, licenças ou dependências específicas aprovados. A criação/importação distingue registro de referência a um cofre existente de restauração de um backup.

**Limites de responsabilidade:** 03 especifica `crates/gui/` e `assets/`; 01 responde por domínio, portas e composição; 02 por integridade, armazenamento, criptografia e recuperação. Nenhuma alteração unilateral de contratos ou arquivos de outros departamentos. Nenhum código executável da aplicação, instalação, alteração de manifesto, publicação ou execução de MA-FND-004 em diante.

## 2. Alternativas e recomendação

| Tema | Alternativas | Recomendação R01 e motivo |
|---|---|---|
| Navegação | Múltiplas janelas / abas de cofres / janela única | Janela única, sessão ativa única proposta; reduz superfícies com dados e corridas de sessão. |
| Acesso inicial | Abrir último automaticamente / lista / assistente obrigatório | Lista de cofres; em instalação vazia, CTA de criação e abertura existente. Nunca desbloquear automaticamente. |
| Identificação bloqueada | Nome/caminho real / aliases neutros / nenhum registro | Registro local mínimo com alias explicitamente autorizado; padrão neutro “Cofre 1”, sem nomes de workspaces, caminho completo ou datas sensíveis. Confirmar metadados com 01/02. |
| Recuperação | Sobrescrever original / restaurar cópia | Cópia em destino diferente por padrão e validação antes de eventual substituição; reduz risco de perda. |
| UI | Iced com widgets padrão / Iced com todos widgets customizados / outro toolkit nativo | Iced confirmado; widgets padrão primeiro, estilo semântico, customizar somente onde necessário (segredos/acessibilidade). Outro toolkit exigiria revisão de decisão, não troca unilateral. |
| Execução | I/O síncrono no update / tarefas assíncronas isoladas / processo separado | Tarefas com worker limitado e estado autoritativo no Core; evita congelamento sem alterar monólito. Chamadas pesadas nunca no thread de UI. |
| Tema | Cor irrestrita / presets / cor livre validada | Cor livre com prévia e validação, presets acessíveis e botão restaurar padrão; rejeitar contraste inválido ou oferecer ajuste explícito. |
| Janela | Moldura nativa / barra de título própria | Moldura Windows nativa no Foundation; menos riscos de foco, redimensionamento e DPI. Título genérico. |
| Fonte | Segoe UI do sistema / Inter embarcada | Sistema inicialmente; Inter estável como candidata caso disponibilidade/legibilidade justifique empacotar. |
| Ícones | Desenho próprio / Lucide selecionado / ícone sem legenda | Lucide estático local candidato, com texto acessível, preservando avisos de licença; sem pacote web/CDN. |

## 3. Arquitetura de informação

O menu público contém Cofres, Aparência e Ajuda local. O menu protegido contém Espaços de trabalho, Configurações do cofre e Backup e recuperação. Barra superior protegida contém alias permitido, indicador de sessão, ações **Bloquear** e **Fechar cofre**. Ações críticas não dependem de menu oculto. Sem navegação para ferramentas futuras ou placeholders que simulem funções inexistentes.

```mermaid
flowchart TD
    A[Inicialização] --> B[Lista de cofres]
    B --> C[Criar cofre]
    B --> D[Abrir existente]
    B --> E[Desbloquear]
    B --> F[Restaurar backup]
    C --> E
    D --> E
    E --> G[Ambiente protegido]
    E --> H[Recuperar acesso]
    H --> E
    F --> E
    G --> I[Workspaces]
    G --> J[Configurações]
    G --> K[Backup e recuperação]
    G --> L[Bloquear ou fechar]
    L --> M[Interface protegida]
    M --> E
    M --> B
```

Rotas de erro/cancelamento descritas adiante. Setas para desbloquear após criação/restauração são recomendações de UX: o Core confirma a conclusão e a sessão, e o fluxo pode diferir caso a transação ainda exija confirmação da chave. Configuração global é possível sem cofre ativo; a configuração interna requer sessão válida.

## 4. Fluxos e wireframes de baixa fidelidade

Wireframes são arranjos de regiões e componentes, não código nem design final. Todos os dados de exemplo são fictícios. Campos de credenciais aparecem vazios em mockups. Textos entre colchetes indicam controles. Cada ação tem rótulo explícito e alternativa por teclado.

### WF-01 — Primeira abertura / biblioteca de cofres

| Cabeçalho | My Another · [Aparência] [Ajuda] |
|---|---|
| Corpo sem registros | Seus cofres; “Comece criando um cofre ou abra um existente neste computador.” |
| Lista quando houver registros | Cofre 1 · Bloqueado · [Desbloquear]; Cofre 2 · Bloqueado · [Desbloquear] |
| Ações | [Criar cofre] [Abrir cofre existente] [Restaurar backup] |
| Estado auxiliar | Operação local · sem conta online |

Inicializar preferências públicas e referências permitidas → lista vazia, lista pronta ou mensagem de falha de leitura com [Tentar novamente]. Nunca fazer leitura de dados internos antes da autorização. Se referência não estiver disponível, oferecer localização novamente ou remover apenas o atalho (não apagar arquivo). Não confundir remover referência com exclusão de cofre. Exclusão física de cofre fora da R01 até política aprovada.

### WF-02 — Criar cofre (assistente de etapas)

| Etapa | Região central | Rodapé |
|---|---|---|
| 1. Local | Nome/alias permitido, [Escolher pasta], destino visível só durante seleção | [Cancelar] [Continuar] |
| 2. Proteção | [Senha], [Confirmar senha], requisitos aprovados, mostrar/ocultar mediante ação explícita | [Voltar] [Continuar] |
| 3. Criação | Revisão sem segredos; [Criar cofre]; progresso indeterminado | [Cancelar] se permitido |
| 4. Recuperação | Instrução de guardar chave separada; ação controlada para apresentação única, confirmar guarda | [Concluir] |

O pedido de criação exige aprovação explícita do destino; GUI não cria arquivo nem define política de senha. Campo de confirmação permite comparação transitória, sem persistência. O fluxo recebe apenas o material de recuperação estritamente necessário à apresentação autorizada, nunca chaves de dados; coordenação de 02 obrigatória. Não exibir chave em notificação, título, toast ou diagnóstico. Se falhar antes de concluir, Core informa se nada foi criado ou se há um cofre recuperável/incompleto e ação segura. Não solicitar recriação automática nem apagar artefatos por conta própria. A conclusão requer estado confirmado pelo Core. Cancelar na apresentação da chave, fechamento e suspensão exigem fluxo de retomada/invalidade definido em 01/02; não perder acesso nem presumir chave guardada.

### WF-03 — Abrir/importar cofre existente

| Cabeçalho | Abrir cofre existente |
|---|---|
| Corpo | [Selecionar arquivo/pasta] · tipo conforme 02; revisão do destino e opção de registrar referência local aprovada |
| Ações | [Cancelar] [Validar e abrir] |
| Estado | Validando… / não encontrado / formato incompatível / cofre ocupado |

Proposta: somente registrar referência, sem duplicar ou mover automaticamente arquivos. Se produto exigir cópia/importação material, criar fluxo separado, com destino e espaço, verificação, transação e consentimento. Duplicata identificada pelo Core (não por comparação textual de caminho), ofertar abrir referência existente. Se houver versão incompatível, não sugerir migração automática sem backup e política aprovados; abrir somente se possível com segurança. Se seleção for backup, encaminhar ao fluxo WF-10, sem tratá-lo como banco ativo.

### WF-04 — Desbloqueio

| Região | Conteúdo |
|---|---|
| Cabeçalho | Desbloquear cofre · alias público permitido ou rótulo neutro |
| Formulário | [Senha mascarada] [Mostrar senha] (padrão oculto) |
| Ações | [Voltar aos cofres] [Desbloquear] |
| Auxiliar | [Esqueci a senha — recuperar acesso] |
| Espera | “Desbloqueando…” · [Cancelar] se disponível |

O submit entrega a senha a um comando de vida curta e limpa campo/opções de revelação imediatamente. Sem senha geral. Erro de credencial → campo vazio e nova tentativa, com mensagem sanitizada; atraso e limite vêm da política do Core, ainda pendente. Falha de arquivo/versão/integridade exige orientação específica segura, nunca afirmar corrupção a partir de senha errada. Sucesso somente com sessão autorizada, nova geração e lista interna solicitada.

### WF-05 — Ambiente protegido e workspace

| Região | Conteúdo |
|---|---|
| Barra superior | My Another · Cofre 1 · Sessão aberta · [Bloquear] [Fechar cofre] |
| Lateral | Espaços de trabalho · Configurações do cofre · Backup e recuperação |
| Central | Espaços de trabalho · [Novo espaço] · “Nenhum espaço criado” ou lista “Pessoal”, “Estudos” (fictícios) |
| Detalhe | Workspace selecionado · [Renomear] · informações básicas autorizadas |
| Rodapé | Estado da última operação, sem segredo |

Criar/renomear: diálogo com nome, validação authoritative do Core (limites, unicidade e Unicode pendentes), [Cancelar] [Salvar]. Seleção por ID opaco, nunca por índice visual. Atualizar lista apenas com resultado confirmado; operação falha mantém estado anterior válido. Estado vazio intencional, sem notas, agenda, finanças, gráficos ou controles não funcionais. Exclusão de workspace não oferecida até política aprovada. Caso autorizada posteriormente: consequências, nome/destino verificado, exigir confirmação explícita e critérios de recuperação.

### WF-06 — Bloqueio, troca, fechamento e saída

| Estado | Superfície pública | Ação |
|---|---|---|
| Bloqueando | “Protegendo o cofre…”; sem dados internos | Aguardar |
| Bloqueado confirmado | “Cofre bloqueado” | [Desbloquear] [Voltar aos cofres] |
| Falha de bloqueio | “A proteção visual está ativa, mas não foi possível confirmar o bloqueio.” | [Tentar bloquear novamente] [Encerrar com segurança] se autorizado |
| Fechando | “Encerrando sessão…” | Aguardar confirmação |
| Fechado confirmado | Lista de cofres | Escolher outro |
| Saída | Estado neutro; confirmar operação relevante ainda em andamento antes do encerramento | [Aguardar] ou ação segura informada |

Bloqueio manual acessível em toda tela protegida, inclusive modal e operação longa. Propostas: após 5 min de inatividade; bloquear ao trocar de cofre, fechar sessão Windows, suspender e retomar de estado incerto. A política é do Core; relógio monotônico e eventos Windows como sinais. A GUI deve esconder conteúdo imediatamente no pedido/evento, invalidar geração de sessão e limpar formulários, caches, listas, diálogos, previews, árvore de acessibilidade e mensagens sensíveis; não aguardar I/O para ocultar. Core revoga novas operações, coordena transação em curso e informa confirmação de bloqueio/recursos. Um retorno tardio não reabre a interface. **Ocultar tela não significa cofre bloqueado.** Não oferecer cancelamento para voltar à sessão depois de iniciado o bloqueio. Sem troca para B até A estar fechada/segura por decisão do Core. Em falha, interface neutra, sem opção de visualizar dados de A, sem destruição automática de dados. Reentrada só após encerramento confirmado ou procedimento de recuperação autorizado, seguido de nova autenticação. Processo não deve ser morto pela GUI como estratégia normal de segurança.

### WF-07 — Configurações globais / aparência

| Região | Conteúdo |
|---|---|
| Cabeçalho | Configurações · Aparência |
| Formulário | Tema [Automático] [Claro] [Escuro]; destaque [seletor/presets]; escala [padrão do sistema / ajuste opcional] |
| Prévia | Botão ativo, foco, link, erro, aviso, sucesso, texto sobre superfície |
| Ações | [Restaurar padrão] [Cancelar] [Aplicar] |
| Rodapé | Versão; ajudas e licenças locais (quando disponíveis) |

Aplicar tema sem reiniciar, sem tocar sessão nem revelar conteúdo; se falhar ao salvar, preservar preferência efetivamente persistida ou indicar que a prévia não foi salva. Automático acompanha tema do Windows; respeitar contraste elevado acima da escolha de destaque. Configuração global contém só preferências não sensíveis aprovadas. Nenhuma credencial ou caminho de backup interno neste armazenamento.

### WF-08 — Configurações protegidas

| Região | Conteúdo |
|---|---|
| Cabeçalho | Configurações do cofre |
| Segurança | Política efetiva de bloqueio; [Alterar senha] se contrato aprovado; estado de recuperação |
| Backup | Destino, frequência, retenção, última execução confirmada; [Alterar configurações] |
| Rodapé | [Cancelar] [Salvar] ou confirmação específica |

Alterar senha proposta: credencial atual, nova senha, confirmação; reautenticação e resultado atômico do Core/02. Não mostrar parâmetros ainda não aprovados como configuráveis. Se for apenas leitura, mostrar regra efetiva, não controles falsos. Gestão/rotação da chave de recuperação requer nova decisão e contrato; não prometer revelar a chave antiga. Mudanças de política desconectam/renovam sessão conforme Core. Configuração interna só persiste criptografada segundo contrato de 02.

### WF-09 — Backup, histórico e verificação

| Região | Conteúdo |
|---|---|
| Cabeçalho | Backup e recuperação · [Criar backup] |
| Resumo | Automático: estado efetivo; próxima execução estimada ou “não agendado”; última tentativa com resultado |
| Histórico | Data, tamanho se permitido, tipo manual/automático, estado: pendente, criado, verificado, falhou, indisponível |
| Ações por item | [Verificar] [Restaurar como cópia] |
| Preferências | [Configurar destino] · instrução sobre cópia em mídia separada |

Criar: escolher destino → revisar cofre/destino autorizado, espaço quando informado e opção disponível → confirmar → aguardar → “Backup criado” apenas com persistência confirmada; “Verificado” apenas quando escopo de verificação confirmado (integridade/autenticidade e abertura quando aplicável). Nunca dizer “recuperável com certeza”. Falha de mídia/armazenamento, conflito ou interrupção não apaga backup anterior. Agendamento recomendado no baseline: 24h com app executando em condição segura, retenção 7 diários/4 semanais/3 mensais, pré-migração; pendentes de aprovação. Mostrar atraso/mídia ausente e que app fechado não executa backup. Se sessão bloqueada, somente operação expressamente autorizada pelo Core, com status público mínimo; histórico fica oculto. Não apresentar backup como sincronização em nuvem. Em destino no mesmo disco, explicar risco de perda física conjunta.

### WF-10 — Restaurar backup (público/protegido)

| Etapa | Região central |
|---|---|
| 1. Origem | Selecionar backup ou item de histórico, sem expor detalhes sensíveis publicamente |
| 2. Validar | Informar credencial compatível com backup, se necessária; versão e estado sanitizado |
| 3. Destino | Nova pasta/cofre recomendado; alerta de retorno ao estado na data do backup |
| 4. Revisão | Origem e destino autorizados, consequências; [Cancelar] [Restaurar cópia] |
| 5. Resultado | Cópia validada/pendente/falha; [Abrir cofre restaurado] apenas se Core autorizar |

Restauração não é redefinição de senha. Backup antigo pode exigir credencial vigente quando criado; comunicar sem expor detalhes. Não sobrescrever original antes de validação. Substituição em-place não oferecida nesta proposta inicial; caso necessária, política de snapshot do original, reautenticação, identificação do alvo, confirmação específica e janela não cancelável claramente indicadas. Se conflito de ID ou cofre ativo, Core define isolamento e remapeamento; GUI não inventa ID. Em falha manter original e indicar tratamento do destino parcial conforme Core, sem apagar por conta própria.

### WF-11 — Recuperar acesso (chave válida)

| Etapa | Região central |
|---|---|
| 1 | Selecionar cofre e ler explicação de recuperação offline |
| 2 | [Chave de recuperação mascarada] · [Validar] |
| 3 | [Nova senha] [Confirmar senha]; requisitos efetivos |
| 4 | “Redefinir senha deste cofre?” · [Cancelar] [Redefinir senha] |
| 5 | Resultado confirmado; [Desbloquear com nova senha] |

A etapa 2 não cria sessão de leitura de dados; eventual autorização de recuperação é transitória, escopada, revogável, preferencialmente handle opaco, nunca chave de dados. 01/02 podem recomendar submissão única de chave e nova senha para atomicidade e menor exposição. Cancelar/timeout/bloqueio revoga autorização. Chave inválida ou ausente não dá acesso. Chave válida não garante recuperação de banco danificado; a redefinição depende da integridade e do contrato. Após alteração atômica confirmada, exigir novo desbloqueio; informar política de rotação e credenciais em backups antigos apenas quando aprovada.

## 5. Estados da interface e regras de segurança

Não usar booleano isolado `is_locked`. Proposta: três eixos independentes: estado autoritativo de ciclo de vida (01), barreira visual (03) e estado por operação (01/02). O Core emite snapshot mínimo, versionado e sanitizado; o GUI mantém uma geração local para invalidar visualizações.

| Estado conceitual | Barreira visual | Operações permitidas / saída |
|---|---|---|
| Inicializando / carregando | Pública neutra | Progresso e falha com retry |
| Sem cofre | Pública | Criar, abrir, restaurar, aparência |
| Criando / abrindo / desbloqueando | Pública, formulários efêmeros | Cancelar se seguro; aguardar sucesso autoritativo |
| Desbloqueado confirmado | Protegida, somente sessão corrente | Workspaces, configurações internas, backup, bloquear/fechar |
| Bloqueando | Oculta imediatamente | Sem acesso interno; aguardar |
| Bloqueado confirmado | Pública | Desbloquear, fechar referência; política de backup sem sessão pendente |
| Fechando / trocando | Oculta | Aguardar confirmação; depois seleção |
| Falha recuperável | Respeita barreira; se segurança incerta, oculta | Erro sanitizado, retry somente se permitido |
| Falha de bloqueio / sessão incerta | Oculta, sem rótulo de sucesso | Retry de bloqueio/fechamento; não reativar dados |
| Recuperando / restaurando | Pública neutra (ou fluxo protegido enquanto autorizado) | Etapas e ações contratadas; sem acesso extra |
| Encerramento | Oculta | Core conclui/cancela com segurança; nova abertura começa bloqueada |

Operações: `Idle`, `Loading`, `Empty`, `Busy(cancellable?)`, `ConfirmDestructive`, `CancelRequested`, `Cancelled`, `Succeeded`, `Failed(retryable?)`, `Reconciling` são rótulos semânticos, não tipos Rust propostos como fixos. Empty só após resposta bem-sucedida vazia; skeleton não deve mostrar dados antigos. Busy impede double-submit e ações conflitantes, mas mantém navegação segura e Bloquear. Confirmação destrutiva descreve alvo/efeito e oferece Cancelar em foco padrão; Enter não dispara ação destrutiva automaticamente. CancelRequested não é Cancelled; se commit venceu a corrida, reconciliar resultado. Timeout não implica rollback.

### 5.1 Segredos, clipboard e visibilidade

- Senha e chave-digitada somente em formulário necessário, mascaradas por padrão, sem autosave, preenchimento lembrado, histórico, debug, analytics ou logs. Revelação explícita e temporária, termina ao perder foco, sair, enviar, trocar, suspender ou bloquear.
- Preferir buffer efêmero com propriedade definida; evitar Clone/Debug de valores secretos; mensagens de UI com dados transitórios exigem revisão de 02. A API TextInput de Iced documenta entrada segura visual e callbacks de texto; isso não comprova limpeza, ausência de clones ou política de clipboard. Auditar widget/runtime/IME, considerar componente especializado se necessário. Não afirmar zeroização absoluta de String, buffers de renderização, SO ou dumps.
- Ao enviar, transferir a credencial ao Core conforme contrato e descartar buffer visual imediatamente; no erro pedir digitação novamente. Limpeza também em cancelamento, navegação, timeout, perda de sessão; reduzir cópias transitórias, inclusive confirmação.
- Proposta: permitir colar deliberadamente em campo mascarado (compatibilidade com gerenciadores de senha); nunca ler clipboard fora de gesto explícito, nunca oferecer copiar/cortar senha/chave de recuperação por padrão, nunca auto copiar a chave. Bloquear shortcuts equivalentes se widget permitir; validar com teclado, menu de contexto e UI Automation. Não sobrescrever clipboard alheio no bloqueio. O Windows pode manter histórico e sincronizar clipboard; o aplicativo não controla todos os clientes/históricos [R7].
- Chave de recuperação: apresentação transitória e explícita exclusivamente na etapa de guarda; texto orienta anotação em local seguro e separado. Exportação de chave, se proposta por 02, depende de política e consentimento separados; não embutir junto ao backup e não prometer que arquivo local seja protegido. Sem credenciais reais nos exemplos.
- Após pedido de bloqueio: cancelar exposição, descartar widgets e view-models internos, não apenas cobrir a tela; fechar modais, limpar filas visualizáveis, nomes de workspaces, prévias, validações e resultados atrasados. Título de janela e notificações do sistema não carregam informações confidenciais. Testar miniaturas do Windows e UIA; não prometer impedir captura de tela por outros processos ou acesso de malware.
- Exibir alias público apenas conforme política aprovada; por padrão a tela de bloqueio usa rótulo neutro. Caminhos podem conter nomes sensíveis: só em contexto permitido de seleção/revisão, nunca em erros/diagnóstico público.
- Sem acesso de recuperação universal; não coletar credenciais do usuário em chat, suporte ou logs.

## 6. Design system Adaptive — proposta

### 6.1 Tokens semânticos

Valores abaixo partem das duas paletas em DESIGN_SYSTEM.md, com complementos R01. Nomes são conceitos, não assinaturas. Unidades lógicas (DIP); cores sRGB opacas.

| Token | Midnight (escuro) | Claro | Uso |
|---|---|---|---|
| Background | #10141C | #F8FAFC | fundo |
| Sidebar | #171D28 | #EEF1F5 | menu |
| Surface | #1D2635 | #FFFFFF | cartões, campos, diálogos |
| TextPrimary | #E2E8F0 | #1E293B | texto |
| TextSecondary | #AAB8CB | #475569 | detalhes e placeholders |
| BorderInteractive | #74839A | #64748B | limites necessários de controles |
| Accent | #79A8ED | #285B9E | seleção, botão primário, link |
| OnAccent | #10141C | #FFFFFF | texto do botão primário |
| Focus | #79A8ED | #285B9E | anel externo em superfície; dupla borda quando adjacente ao destaque |
| Danger | #FCA5A5 | #B91C1C | erro/ação perigosa |
| Warning | #FCD34D | #854D0E | aviso |
| Success | #86EFAC | #166534 | confirmação |
| DisabledForeground | TextSecondary | TextSecondary | texto legível; ícone e estado, sem depender da opacidade |
| SelectedSurface | Surface + contorno Accent | Surface + contorno Accent | seleção com rótulo/ícone; não só cor |

Contraste calculado com luminância relativa WCAG em cores sólidas (sRGB → linear; L = 0,2126R + 0,7152G + 0,0722B; razão = (L_mais_claro + 0,05)/(L_mais_escuro + 0,05)). Valores mínimos abaixo entre Background, Sidebar e Surface para tokens de texto/controle:

| Par | Escuro | Claro | Meta proposta |
|---|---:|---:|---|
| Texto primário / fundos | 12,34:1 | 12,91:1 | ≥ 4,5:1 |
| Texto secundário / fundos | 7,55:1 | 6,69:1 | ≥ 4,5:1 |
| Borda interativa / fundos | 3,95:1 | 4,20:1 | ≥ 3:1 |
| Accent / fundos | 6,25:1 | 6,02:1 | ≥ 4,5:1 se texto |
| OnAccent / Accent | 7,58:1 | 6,82:1 | ≥ 4,5:1 |
| Danger / fundos | 8,01:1 | 5,71:1 | ≥ 4,5:1 |
| Warning / fundos | 10,55:1 | 6,05:1 | ≥ 4,5:1 |
| Success / fundos | 10,83:1 | 6,29:1 | ≥ 4,5:1 |

**Evidência desta R01:** cálculo numérico local dos pares acima em Python 3, sem dependências, arredondamento a duas casas. Não é teste de renderização nem conformidade de acessibilidade. Borda não utilizada como texto secundário (no claro, 4,20:1 em Sidebar). Objetivos inspirados em WCAG 2.2 e WCAG2ICT [R5], sem declarar certificação. Texto grande pode ter meta normativa inferior, mas usa 4,5:1 como alvo interno simplificado. Indicador de foco e limite gráfico significativo ≥3:1 com a cor adjacente. Estados hover/pressed não devem reduzir contraste abaixo das metas; manter tokens e variar contorno, peso, sublinhado, ícone ou cor validada. Conferir pares efetivos incluindo anti-aliasing, seleção, foco, modais, estados de erro e escala.

### 6.2 Seleção de destaque e tema

Seleção de cor com hexadecimal/presets, diálogo de prévia e validação em tema claro + escuro. Armazenar preferências não sensíveis `Mode (Auto/Light/Dark)` e componentes de destaque ou dois valores derivados e validados. Se cor não alcançar contraste, oferecer variante clara/escura ajustada explicitamente (preserva matiz quando possível) e explicar; se nenhuma combinação válida, impedir aplicar e preservar última válida. Nunca aceitar silenciosamente cor ilegível ou sobrescrever preferência após seleção inválida. Para botão, escolher OnAccent claro/escuro que atinja 4,5:1; texto/link e foco precisam contraste em superfícies. Alto contraste Windows tem prioridade: usar cores de sistema quando comprovadamente integráveis ou fallback de alto contraste testado, sem reset da preferência. Tema automático mantém escolha e resolve preferência do SO; se falhar, último tema resolvido ou claro seguro, com informação não intrusiva. Não inferir política de segurança da aparência.

### 6.3 Tipografia, espaçamento e componentes

| Item | Proposta |
|---|---|
| Fonte | Segoe UI instalada, fallback de sistema; Inter candidata (ver licença). Teste diacríticos pt-BR, números, emoji/fallback. |
| Tamanhos | 12 DIP legenda não essencial; 14 texto secundário; 16 corpo/inputs; 20 título de seção; 28 título de tela. Sem texto crítico abaixo de 14. |
| Pesos | Regular 400, médio 500, semibold 600 conforme fonte; evitar dependência exclusiva de peso. |
| Escala | 4, 8, 12, 16, 24, 32, 48 DIP; padding página 24 (12 compacto), gap 16, cartão 16. |
| Dimensões | Botões e campos 40 DIP de altura mínima; controles críticos 44; hit-area mínima 32×32 (preferir 40×40). |
| Raio | 6 campos/botões; 10 cartões/diálogos; borda 1–2 DIP; foco 2 DIP com espaço 2. |
| Janela | Inicial 1120×720 DIP se área permitir; mínimo pretendido 640×480 ou menor conforme área útil/dimensionamento do monitor (validar). Sem posição forçada fora da tela. |
| Layout | ≥1000 DIP lateral 232; 760–999 DIP navegação compacta com rótulos; <760 DIP menu acessível tipo painel/aba e conteúdo vertical único. Não esconder bloquear. |
| Scroll | Listas virtualizáveis se necessário; diálogos com corpo rolável e rodapé alcançável, sem scroll horizontal em formulários. |
| Motion | Sem animação essencial; preferir instantâneo/curto; respeitar redução de movimento do Windows quando disponível. |
| Componentes | AppShell, VaultCard, WorkspaceList, Button (primary/secondary/destructive/quiet), Field, SecretField, Dialog, EmptyState, Alert, Progress, ThemePicker, BackupHistory, SessionShield. |

Cada componente documenta normal, hover, pressed, focus, disabled, busy, erro; sem diferença semântica baseada exclusivamente em cor. Inputs com label visível, hint fora do placeholder, erro associado ao campo. Cards com botão explícito. Alertas persistentes para falha relevante; toast efêmero só para sucesso não sensível e sem roubar foco. Para operações sem estimativa não usar porcentagem inventada. Rótulos localizados por catálogo de strings (pt-BR candidato), plurais, datas, hora e números conforme locale escolhido; erros tipados independentes do idioma.

### 6.4 Acessibilidade Windows e DPI

Tab/Shift+Tab percorrem em ordem visual e sem armadilhas; setas em listas, rádio e seletor; Space/Enter ativam controle apropriado; Escape cancela modal apenas quando seguro. Foco após navegação vai ao título operacional/primeiro campo, erro ao primeiro inválido, ao fechar diálogo volta ao invocador se ainda permitido. Modal prende foco só enquanto aberto e tem saída segura. Atalhos propostos: Ctrl+L bloquear (não conflitar com campo de texto), Ctrl+, aparência/configuração conforme contexto, Esc retornar/cancelar, Ctrl+Tab não troca cofre. Evitar Ctrl+W para saída irreversível sem tratamento; nenhum atalho contorna confirmação. Em bloqueio, focar campo vazio ou botão de ação seguro. Nome, função, estado, valor não secreto e descrição acessíveis via UI Automation; testar Narrador e Inspect; campo secreto não pode revelar valor via árvore acessível. Não presumir suporte completo do Iced: gate explícito de integração.

Escala por janela em DIP; 100%, 125%, 150%, 200%, mudança de monitor em execução e área pequena. Evitar dupla escala; medir tamanho lógico e converter apenas na fronteira Win32. Testar 1280×720 físico a 150% e 1920×1080 a 200%, maximizado e janela menor; quando área útil não atingir mínimo, reflow/rolagem/ações alcançáveis sem clipping. Alto contraste, configurações de texto do SO e aumento de fonte, queda para renderizador alternativo se aprovado. Testar acentos, navegação de teclado ABNT2, IME, foco de diálogos de arquivo e recuperação após perda de foco. O Windows notifica mudanças de DPI em janelas aptas [R3]; tratamento concreto Iced a demonstrar.

## 7. Avaliação técnica Iced / integração Windows

Iced 0.14.0 (publicado em 07/12/2025, consultado em 09/12/2026) é candidato documentado. A API Program organiza estado, view, update e assinaturas de eventos; Task permite operações concorrentes e handle de aborto; system oferece tema corrente e eventos de mudança [R1, R2]. Isto favorece arquitetura por mensagens testável. Limitações: não validar desempenho, suporte integral UI Automation, proteção de memória de widgets, comportamento de clipboard, integração nativa de seletores nem suspensão apenas pela documentação. Não instalar ou ativar features nesta revisão.

| Integração | Recomendação / gate |
|---|---|
| Tema Windows | Preferir system::theme/theme_changes do candidato; se insuficiente, adaptador Windows, avaliar UISettings.ColorValuesChanged [R3]. Auto reage sem reiniciar; modo manual ignora tema normal, mas alto contraste prevalece. |
| DPI | Testar suporte do backend Iced; adaptador só se necessário, evitar processamento duplicado de WM_DPICHANGED. |
| Acessibilidade | Investigar suporte real Iced/backend e widgets na combinação escolhida; medir árvore UIA com Narrador/Inspect. Se não atende controles essenciais, propor adaptação local com revisão ou reavaliar opções com 00; não aprovar Foundation com bloqueador crítico. |
| Diálogos de arquivo | Preferir seletor nativo Windows através de adaptador aprovado, rotina UI thread quando exigida pelo SO, sem ler arquivos de cofre na GUI. Avaliar integração sem dependência extra ou rfd/windows (candidatos não validados). Cuidado com histórico de diretórios do SO. |
| Eventos de ciclo de vida | app/01 integra sinal de lock da sessão WTS, suspend/resume, encerramento; eventos de tema/janela em GUI. Registrar e liberar listeners. Windows pode interromper rapidamente na suspensão [R4]; não prometer completar transação antes de suspender. Retomada com barreira fechada, reconciliação e nova autenticação quando exigida. |
| Renderização | Comparar backend padrão e alternativa software disponível na versão/feature escolhida, compatibilidade GPU/driver e uso de memória; versões Windows/arquitetura ainda pendentes. |
| Build/licença | Fixar versão, features mínimas, MSRV, dependências transitivas e revisão de licença somente em MA-FND-004; nenhuma dependência alterada. Embutir assets necessários para execução offline. |

### 7.1 Organização proposta (sem criar arquivos)

| Caminho candidato | Responsabilidade |
|---|---|
| crates/gui/src/app.rs | Estado visual de aplicação + update/view |
| crates/gui/src/navigation.rs | Rotas públicas e protegidas, guardas de sessão |
| crates/gui/src/messages.rs | Eventos, resultados e notificações sem segredos persistentes |
| crates/gui/src/screens/ | Fluxos WF-01 a 11 separados |
| crates/gui/src/components/ | Componentes reutilizáveis, estados e foco |
| crates/gui/src/theme/ | Tokens, resolved theme, validação de contraste, escala |
| crates/gui/src/operations/ | Associação de pedidos, progresso e respostas obsoletas |
| crates/gui/src/platform/ | Ponte visual para tema/DPI/diálogos, se interface aprovada |
| crates/gui/src/i18n/ | Catálogos de texto |
| assets/{branding,fonts,icons}/ | Recursos locais e inventário de licenças |

A integração de eventos de segurança do Windows fica coordenada por app/core, não por GUI como autoridade. Direção de dependências preservada: app → gui/core/storage/recovery; gui → core; sem acesso a adaptadores concretos, SQL, arquivo de cofre ou chave de dados. Core desconhece Iced. Separação de crates não isola memória do mesmo processo.

### 7.2 Fluxo de mensagens e trabalho assíncrono

```mermaid
sequenceDiagram
    participant U as Interface
    participant C as Core
    participant W as Worker 02
    U->>C: Pedido com ID e sessão
    C->>W: Operação autorizada
    W-->>C: Progresso/resultado
    C-->>U: Evento sanitizado
    U->>U: Validar geração e renderizar
```

Modelo semântico: interação produz mensagem; update valida contexto visual, delega caso de uso e agenda Task que aguarda resultado do Core. Worker limitado executa I/O/CPU custosos fora do event loop; não basta encapsular função síncrona em Future. View permanece pura em relação ao domínio. Eventos de tema, janela e lifecycle chegam por Subscription/ponte autorizada. Core serializa alterações de cofre e controla exclusão mútua/commit; UI impede double-click mas não é barreira de concorrência. Progresso por fase/contadores reais e sequência; mensagens adaptadas a catálogo de strings. Sem imprimir enum bruto ou payload. Operações com commit indivisível não são abortadas à força.

Pseudocódigo de semântica, NÃO assinatura nem implementação:

- Enviar pedido: capturar geração, sessão opaca (quando exigida), ID de operação e contexto de tela; registrar estado ocupado → Core valida e aceita/rejeita.
- Receber evento: verificar ID, sessão, geração, rota e sequência; desatualizado → descartar payload visual, nunca reativar sessão; pedir snapshot público de reconciliação se resultado afetar estado global (commit de criação/backup/fechamento). Evento de controle autoritativo de bloqueio/revogação não é descartado só por rota; processar via canal de controle com revisão de estado.
- Cancelar: solicitar cancelamento cooperativo ao Core, manter ocupado até resultado; se já commitado, informar resultado real. Aborto de espera do Task não prova aborto do worker nem rollback; recuperar terminal via Core. Nunca abandonar autorização/recurso de recuperação sem revogação.
- Bloquear: invalidar geração e fechar barreira imediatamente, notificar/reconciliar Core, descartar resultados internos de gerações antigas inclusive após abrir outro cofre. Não esperar fim de backup para ocultar. Progresso global público apenas sem metadados internos e permitido pelo estado.
- Se sessão expirar, mudar ou resposta chegar fora de ordem, não aplicar resultado protegido; Core valida autorização para operações mesmo se GUI possuir evento antigo.
- Tempo limite UI: muda para “Verificando resultado” e oferece reconciliação, não repete efeito automaticamente. Retry de mutação só após resultado terminal conhecido/idempotência definida.
- Limitar fila, coalescer progresso e remover elementos descartados; garantir que ações de bloqueio tenham prioridade, inclusive com fila cheia.
- Fechar aplicação: coordenar evento de saída, sem segredos visíveis; Core define commit/rollback/fechamento; sobreviver a interrupção exige garantias de 02, não da GUI.

## 8. Contratos semânticos propostos (não homologados)

Todos os contratos abaixo são pedidos para revisão conjunta. Produtor de contratos públicos: 01; implementação de armazenamento/recuperação: 02; consumidor GUI: 03. Tipos, Rust signatures, erros exatos, versão de contrato, limites, concorrência e retornos definitivos ainda pendentes.

### 8.1 Envelope comum e autoridade

| Conceito | Semântica mínima solicitada |
|---|---|
| Request ID | Identificador opaco, único na vida do processo, não é autenticação nem substitui validação de sessão. |
| Session reference | Handle opaco não serializável/não exibível; estado autoritativo vinculado ao cofre. Sem chave de dados ou senha em DTO. |
| Generation / revision | Geração visual local e revisão monotônica de snapshot do Core; permite rejeitar stale results. Propor revisão da sessão e identidade de origem acordadas. |
| Progress | Fase tipada, contadores válidos opcionais, cancelamento permitido/não, sequência; sem caminho/segredo. |
| Terminal | Sucesso confirmado, falha sanitizada, cancelado confirmado, conflito ou resultado a reconciliar. Distinguir estado do efeito de estado do canal. |
| Recovery authorization | Efêmera, opaca, limitada à operação, cofre e prazo; revogável; não dá sessão de leitura por si. |
| Error | Categoria pública + ação segura possível + retryable e ID de diagnóstico neutro opcional; nunca mensagem crua de SQL/SO/crypto. |
| Public snapshot | Estado de lifecycle, revisão e referências estritamente autorizadas. Sem metadados internos quando bloqueado/identidade incerta. |
| Protected snapshot | Dados mínimos de workspace/configuração/histórico somente com sessão corrente; sem segredos; descartável. |
| Control event | Revogação/bloqueio, sessão encerrada, exigência de reautenticação; prioritário e reconciliável. |

### 8.2 Casos de uso solicitados

| Caso / produtor | Entrada semântica | Saída/condição / cuidados GUI |
|---|---|---|
| Inicializar/listar referências — 01 | contexto local público | estado/lista pública mínima; nunca abrir conteúdo; erro de registro separado de cofre corrompido |
| Criar — 01/02 | destino aprovado, identificador/rótulo permitido, credenciais transitórias | criação atômica ou estado recuperável; apresentação de material de recuperação com política específica; não repetir criação ambígua |
| Abrir existente — 01/02 | referência/destino selecionado | identidade limpa, compatibilidade, bloqueado ou erro; não retorna dados internos |
| Desbloquear — 01/02 | cofre selecionado, senha efêmera | resultado autenticado e sessão opaca ou erro; sem dica de integridade indevida |
| Bloquear/fechar/trocar — 01/02 | sessão, motivo, pedido | sinal de revogação imediato, depois confirmação/erro; sem efeito visual stale; idempotência recomendada |
| Listar/criar/renomear/selecionar workspace — 01/02 | sessão, ID quando necessário, nome validado | snapshot novo/revisão; validação e conflito tipados; seleção só após confirmação |
| Ajustes globais — 01 | preferências públicas permitidas | configuração efetiva/revisão; sem persistência de conteúdo protegido |
| Ajustes internos — 01/02 | sessão, alteração, reautenticação se necessária | alteração validada/atômica; política efetiva retornada |
| Criar backup — 01/02 | sessão/política autorizada, destino | progresso, resultado e identificação de backup; garantia/escopo declarados; cancelamento seguro |
| Listar/verificar backup — 01/02 | sessão/autorização ou origem pública selecionada | histórico protegido, verificação com escopo explícito, credencial necessária; não usar “verificado” indefinido |
| Restaurar — 01/02 | origem, credencial compatível, destino, confirmação ligada ao pedido | estado de validação da cópia, preservação original, conflito/erro; commit não repetido automaticamente |
| Recuperar senha — 01/02 | cofre, credencial de recuperação, nova senha, confirmação | alteração atômica, invalidação/rotação conforme política; nova autenticação; erros sanitizados |
| Solicitar cancelamento/reconciliar — 01/02 | operação, contexto | aceito/negado/terminal, estado real do efeito; sem vazamento |
| Evento SO/sessão — app/01 | início de suspensão, retorno, sessão Windows bloqueada, inatividade, saída | controle de ciclo de vida; barreira visual imediata; revisão autoritativa posterior |

Credencial entra por caminho específico de vida curta; material de recuperação apresentado uma vez constitui exceção proposta expressa, não DTO de domínio genérico. 02 define ownership, redaction, buffers, descarte e limpeza. A criação/recuperação não deve depender de cópias persistentes de credenciais mantidas pelo GUI. Para operações destrutivas, o Core valida confirmação/atualidade do alvo e reautorização quando exigida; diálogo não substitui esse controle.

## 9. Textos de interface seguros (pt-BR candidato)

| Evento | Texto recomendado | Ação segura |
|---|---|---|
| Credencial rejeitada | “Não foi possível desbloquear este cofre com a credencial informada.” | Digitar novamente ou recuperar acesso |
| Chave rejeitada | “Não foi possível autorizar a recuperação com a chave informada.” | Conferir a chave; não expor diferenças internas |
| Incompatibilidade identificada | “Este cofre ou backup não é compatível com esta versão.” | Orientação local; preservar original |
| Integridade/arquivo não verificável | “Não foi possível validar a integridade deste arquivo. Preserve o original e verifique um backup.” | Verificar outra cópia |
| Cofre ocupado | “Este cofre está em uso ou indisponível para abertura.” | Fechar sessão concorrente de modo seguro, tentar novamente |
| Arquivo/destino ausente | “O local selecionado não está disponível.” | Selecionar novamente |
| Disco sem espaço | “Não há espaço suficiente para concluir a operação no destino.” | Escolher destino liberado |
| Operação em curso | “A operação continua em andamento.” | Aguardar; cancelar se permitido |
| Cancelamento pendente | “Solicitando cancelamento. Aguarde a confirmação.” | Não fechar cegamente |
| Resultado incerto | “Ainda não foi possível confirmar o resultado. Estamos verificando o estado.” | Reconciliar; não repetir automaticamente |
| Falha de bloqueio | “O conteúdo foi ocultado, mas o bloqueio do cofre não foi confirmado.” | Tentar bloquear/encerrar com segurança |
| Backup criado, não verificado | “Backup criado. A verificação ainda não foi concluída.” | Verificar |
| Backup verificado | “Verificação concluída: [escopo aprovado].” | Ver detalhes permitidos |
| Falha de backup | “O backup não foi concluído. Verifique o destino e tente novamente quando possível.” | Orientação; preservar versões anteriores |
| Restauração | “Será criada uma cópia a partir deste backup. Alterações feitas depois da data do backup não estarão nesta cópia. O original será preservado.” | Confirmar destino; cancelar |
| Restauração falhou | “Não foi possível concluir a restauração. Preserve a origem.” | Reconciliar estado da cópia |
| Nova senha confirmada | “Senha alterada. Desbloqueie o cofre com a nova senha.” | Desbloquear |
| Chave de recuperação | “Guarde esta chave em local seguro, separado do cofre e de seus backups. Não compartilhe nem cole em mensagens.” | Confirmar guarda consciente |
| Perda de acesso | “Sem uma senha ou chave de recuperação válida, pode não ser possível recuperar o acesso. Não existe uma senha universal de suporte.” | Consultar cópias/credenciais próprias |
| Mídia no mesmo disco | “Uma cópia no mesmo disco pode ser perdida junto com o cofre se o disco falhar.” | Considerar mídia separada |
| Backup antigo | “Este backup pode exigir a credencial vigente na época de sua criação.” | Informar credencial compatível |

Não mostrar erro de senha para todo evento nem oferecer recuperação como garantia. A categorização pública deve ser revisada por 02 para não criar oráculos de autenticação. Detalhe técnico só com código neutro; nenhum stack trace, nome interno, senha, caminho completo, chave, log de mensagens ou erro bruto. Sem links de upload ou envio de logs a servidor.

## 10. Licenças e ativos

Avaliação documental preliminar:
- Fonte do sistema Windows: usar via mecanismo de fontes instalado se disponível; não copiar/redistribuir Segoe UI sem autorização/licença correspondente. Alternativa Inter, OFL-1.1 [R8], candidata estática, manter texto de licença e copyright da versão escolhida; observar nome reservado e restrições de redistribuição de fonte modificada. Nenhum arquivo baixado/empacotado.
- Lucide [R9]: ISC para conteúdo geral e MIT para ícones derivados de Feather listados pelo projeto; manter os avisos correspondentes à seleção e revisão exata. Usar somente arquivos locais estáticos aprovados, sem pacote web/CDN. Não presumir que licença de ícones cobre marcas.
- Iced e todas dependências: inventário e licenças do conjunto de features/versões a revisar com 01/02. Nenhuma licença do projeto decidida por 03.
- Propor `assets/THIRD_PARTY_NOTICES.md` com nome/componente, caminho, versão/tag/commit, hash, fonte, licença, copyright, modificações e modo de distribuição; incluir textos integrais das licenças requeridas no pacote após revisão. Branding original sujeito à aprovação de Koda.
- Inter/Lucide: licença observada na documentação upstream, branch não fixada neste estágio; tags/hashes dos arquivos e verificação dos avisos são pendências. Não publicar sem a licença do produto aprovada + auditoria.

## 11. Riscos, mitigação e critérios de bloqueio

| ID | Risco | Mitigação proposta / responsável | Residual / gate |
|---|---|---|---|
| RSK-01 | Tela mostra sessão anterior após troca ou callback tardio | Barreira + geração + autorização Core; 01/03 | Testes de corrida obrigatórios |
| RSK-02 | Bloqueio visual confundido com lock real | Estados explícitos, retry e reconciliação; 01/02/03 | Falha de lock sem saída segura bloqueia homologação |
| RSK-03 | Cópias de senhas em widget/Debug/IME | Buffers curtos, redaction e auditoria; 02/03 | Memória/SO não garantidos; acesso indevido demonstrado bloqueia |
| RSK-04 | Clipboard e histórico externos | Sem cópia automática, colar só por gesto; 03 | SO/terceiros podem reter conteúdo |
| RSK-05 | Suspensão/saída durante gravação | Eventos prioritários, transações, reconciliação; 01/02/03 | Interrupção abrupta ainda possível; testar retorno |
| RSK-06 | Backup corrompido / substituição indevida | Escopo de verificação claro, restauração separada e autorização; 02 | Sem promessa de restauração absoluta |
| RSK-07 | UI congela durante KDF/I/O | Worker limitado, progresso real, priorização; 01/03 | Benchmark no hardware aprovado |
| RSK-08 | DPI, contraste e teclado inacessíveis | Tokens medidos, layout responsivo, Narrador/Inspect; 03 | Falha crítica de acesso bloqueia release |
| RSK-09 | Metadados em title, preview, UIA, logs | Minimização, descarte de view e teste com sentinelas; 01/02/03 | Capturas externas/malware fora da garantia |
| RSK-10 | Tema do SO indisponível, alto contraste ignorado | Fallback e ponte validada; 03 | Não homologar opção Auto se falhar |
| RSK-11 | Licença transitiva/ativo incompatível | Auditoria por versão, notices e aprovação; 00/01/02/03 | Bloqueio de distribuição |
| RSK-12 | Cancelamento aparenta sucesso/permite repetir commit | Canal terminal/reconciliação + exclusão mútua; 01/02 | Operação incerta bloqueia ações conflitantes |
| RSK-13 | Chave mostrada e depois perdida na criação | Etapa explícita de guarda, estados de conclusão/retomada; 02 | Definir procedimento seguro antes de implementar |
| RSK-14 | Ausência da janela útil em alta DPI/monitor pequeno | Reflow, scroll, reposicionamento seguro; 03 | Ações essenciais sempre alcançáveis |
| RSK-15 | Lista pública vira inventário sensível | Alias neutro, exclusão de referência sem apagar arquivo; 01/02/03 | Política de exposição precisa aprovação |

## 12. Matriz de testes futuros — sem execução funcional

Todos os testes abaixo estão **planejados / não executados**. Metas de latência, DPI e ambiente são propostas, sujeitas a ratificação. Usar exclusivamente cofres temporários fictícios, strings-sentinela sintéticas, adaptadores simulados e falhas injetadas. Não coletar dump ou credencial real. Registrar toolchain/Windows, resolução/DPI, GPU, renderer, RAM, CPU, versão/feature, IDs, passos, esperado, observado, resultado, captura sanitizada e limitações. Em integração, preservar origens e operar em diretórios descartáveis.

| ID | Preparação e ação | Critério objetivo proposto | Tipo / responsável |
|---|---|---|---|
| GUI-T01 | Iniciar sem registros / com referências / ler registro inválido | Exibe vazio/lista/erro correspondentes; nenhum dado interno ou desbloqueio automático | UI simulado 03/01 |
| GUI-T02 | Criar, cancelar antes e durante transação, repetir clique | Uma operação aceita; estado final corresponde ao Core; sem artefato inesperado ou promessa incorreta de cancelamento | Integração 01/02/03 |
| GUI-T03 | Abrir arquivo existente duplicado, ausente, versão incompatível | Sem duplicação automática, sem alteração do original, mensagem tipada e seleção de ação segura | Integração |
| GUI-T04 | Desbloquear com credencial sintética correta/incorreta | Somente sessão válida mostra workspaces; falha mantém máscara e campo limpo | Integração |
| GUI-T05 | Criar/listar/renomear/selecionar workspace, rejeitar nome/conflito | Snapshots correspondem à sessão; seleção por ID, falha mantém estado válido; sem exclusão não aprovada | UI + integração |
| GUI-T06 | Testar Tab/Shift+Tab, setas, Enter, Escape em WF-01 a 11 | 100% ações essenciais alcançáveis sem mouse, foco visível, ordem lógica e nenhum trap não intencional; confirmar destrutiva não é default | Windows manual |
| GUI-T07 | Narrador e Inspect/UIA em telas e modais | Rótulo/função/estado dos controles essenciais acessíveis, alertas identificáveis, nenhum valor secreto exposto | Windows manual |
| GUI-T08 | Claro, escuro, Auto; alternar Windows 5 vezes sem reiniciar | Tema resolvido acompanha sistema em Auto, modo manual permanece; nenhum reset de sessão/config, prazo proposto ≤1s após evento recebido | Windows |
| GUI-T09 | Calcular pares de todos estados, presets e cores limite | ≥4,5:1 texto normal, ≥3:1 foco/contorno essencial; inválida rejeitada/ajustada com consentimento; última válida preservada | Unitário + visual |
| GUI-T10 | Testar DPI 100/125/150/200%, mover entre monitores, resoluções 1280×720 e 1920×1080 | Botões essenciais visíveis ou alcançáveis por teclado/scroll, sem sobreposição/truncamento crítico, sem dupla escala | Windows |
| GUI-T11 | Alto contraste e tamanho de texto aumentado, redução de movimento | Controles legíveis, foco perceptível, erros identificáveis sem cor, nenhuma etapa depende de animação | Windows |
| GUI-T12 | Worker simulado de 30s (I/O/KDF) com UI em uso | Foco/animação/navegação segura respondem; 30 interações medidas, p95 ≤100ms do evento ao feedback em hardware ratificado; sem percentuais inventados | Benchmark 01/03 |
| GUI-T13 | Double-submit, operações conflitantes, fila cheia | Uma mutação aceita por escopo/ID conforme Core; pedido de bloqueio não fica atrás da fila | Integração |
| GUI-T14 | Cancelar antes de efeito, durante worker, no commit | Terminal distingue cancelado/commit/erro; sem efeito duplicado, sem “cancelado” prematuro; não reabre sessão | Integração |
| GUI-T15 | Induzir timeout/resultado tardio, entregar respostas em ordem inversa | Reconciliar versão; 0 resultados obsoletos reaplicados; retry só autorizado | Unitário + integração |
| GUI-T16 | Abandonar formulário, alternar tema/tela, lock durante segredo digitado/mostrado | Campos limpos, sem revelação após evento; clipboard não recebe segredo por ação copiar/cortar; colagem explícita funciona segundo política | UI + auditoria |
| GUI-T17 | Bloquear em cada tela/modal e sob worker ativo | Na primeira renderização seguinte nenhum sentinel protegido na UI; meta proposta ≤100ms após evento recebido; estado “bloqueado” apenas com confirmação | Integração |
| GUI-T18 | Injetar falha de lock, atraso e gravação pendente | Ocultação imediata, aviso não afirma lock, não abre B, sem retorno de dados; retry/fechamento coordenado | Integração |
| GUI-T19 | A → bloquear → fechar → B; injetar callback de A | 0 dados de A em B, incluindo toast, seleção, árvore UIA, histórico | Integração |
| GUI-T20 | Inatividade no limite aprovado, Windows lock/unlock, suspend/resume e saída | Core aplica regra aprovada, não restaura sessão automaticamente quando incerta; retorno a barreira segura, nova autenticação | Windows |
| GUI-T21 | Backup manual/automático, falta de mídia/espaço, app fechado, cofre bloqueado | Status reflete efeito real e política; anterior permanece; sem texto “verificado” antes do resultado; sem operação automática impossível | Integração |
| GUI-T22 | Verificar backup bom, corrompido, credencial incompatível | Resultado tipado e escopo claro; 0 falsos verificados; logs sanitizados | Integração |
| GUI-T23 | Restaurar em cópia, conflito de destino, versão antiga, falha interrompida | Original com hash inalterado; cópia só aberta/registrada após autorização; falha não destrói original | Integração |
| GUI-T24 | Recuperação válida/inválida, cancelar entre etapas e credencial antiga | Só autorização válida permite redefinir; sessão nova exige autenticação; resultado corresponde à atomicidade de 02 | Integração |
| GUI-T25 | Inspecionar logs, títulos, tooltips, toasts, UIA, UI screenshots e miniaturas após lock | 0 ocorrência de sentinelas de segredo/workspace/caminho sensível nessas superfícies sob controle do app; documentar limites do SO | Auditoria conjunta |
| GUI-T26 | Cortar rede durante execução e iniciar sem conectividade | Fluxos essenciais completam offline; zero conexões externas originadas pelo app durante observação | Windows |
| GUI-T27 | Reiniciar app e alternar preferência global/interna | Global reaplicada, internas só após autenticação; nenhum segredo em configuração pública | Integração |
| GUI-T28 | Inspecionar pacote de distribuição futuro | 100% ativos/dependências rastreáveis e avisos presentes; sem recurso baixado em runtime; licença produto aprovada | Revisão conjunta |
| GUI-T29 | Falha em submissão da criação antes de guarda da chave e retomada | Estado de cofre/guarda correto, opção segura contratada, nenhuma chave persistida pela GUI; sem regenerar às cegas | Integração |
| GUI-T30 | Navegar sem autorização para rotas protegidas / mensagem manual stale em testes | Barreira impede acesso visual e Core rejeita operação sem sessão válida | Unitário + integração |

### 12.1 Gate para futura homologação

MA-FND-008 só após contratos aprovados/MA-FND-004 e dependências conforme TASKS.md. MA-FND-009/010 exigem build/testes de Windows e revisão por Direção. Passagem futura requer todos os testes críticos acima aprovados ou desvios explicitamente tratados pela Direção (sem esconder falhas), fmt/check/clippy/build/test do workspace documentados, ausência de vazamentos reproduzíveis e verificação de segurança por 02. Não se declara conformidade integral WCAG, invulnerabilidade ou recuperação garantida. Para latência, medir com relógio monotônico e registrar p95; excluir suspensões que impedem processamento, mas testar retorno separadamente.

## 13. Decisões pendentes (IDs de proposta, não MA-DEC aprovadas)

| ID | Questão para 00 | Recomendação 03 / consulta |
|---|---|---|
| GUI-P01 | Sessão única e uma janela? | Sim; 01 confirmar coexistência e bloqueio/fechamento |
| GUI-P02 | Alias público, registro e importação? | Alias neutro e referência local mínima; 01/02 definir exposição e deduplicação |
| GUI-P03 | Tema padrão e idioma? | Auto inicial, Midnight escuro, claro da R01 e pt-BR; validar tokens e fallback |
| GUI-P04 | Dimensão, zoom, moldura, critérios de acessibilidade? | Adaptativo DIP e moldura nativa; gates de teclado, Narrador, DPI e contraste |
| GUI-P05 | Iced 0.14.0, features, versão Windows, estratégia UIA/renderer? | Candidato a benchmark; 01/03 validar com 02 cadeia/licenças |
| GUI-P06 | Tempo de bloqueio, gatilhos, atraso, falha de lock? | 5 min e blocos por troca/suspensão/sessão SO propostos, Core autoritativo; 01/02 confirmar thresholds/revogação |
| GUI-P07 | Senha, clipboard, apresentação/guarda da chave, cancelamento? | Mascarar, colagem voluntária, sem cópia por padrão; 02 definir formato/ownership/retomada e política de senha |
| GUI-P08 | Backup automático e retenção? | 24h/7-4-3 conforme proposta existente; 02 definir agendamento, mídia e lock |
| GUI-P09 | Restauração/identidade/credenciais antigas? | Cópia por padrão; substituir somente com política aprovada, 01/02 |
| GUI-P10 | Exclusão de workspace/cofre? | Não oferecer exclusão física até política, confirmação, recuperação e limites aprovados |
| GUI-P11 | Settings globais/internos e alteração de senha? | Separar estritamente; 01/02 especificar operações e reautenticação |
| GUI-P12 | Fonte, ícones e licença? | Sistema e Lucide candidato; Inter opcional; versão/licenças definitivas com 00/01 |
| GUI-P13 | Critérios de latência, cancelamento e operação incerta? | Worker limitado, p95 alvo 100ms, terminal/reconciliação; 01/02 acordar |
| GUI-P14 | Fornecimento de eventos Windows/integração do ciclo de vida? | app/01 sinaliza e GUI fecha barreira; validar suspensão/retorno antes do release |

IDs GUI-Pxx são para revisão, não alteram MA-DEC-001 a 009 nem criam decisões oficiais.

## 14. Dependências e handoff

### Para 01 — Core & Architecture (Direção encaminhar)
1. Aprovar/ajustar máquina de estados e separação entre barreira e bloqueio; como Core informa revogação, confirmação, falha e recuperação?
2. Qual granularidade de sessão/operação/revisão/geração e regra de reconciliação? Como controlar perda de mensagem e commit após cancelamento?
3. Qual política de uma sessão, múltiplas instâncias e troca? Quais metadados/aliases podem existir fora do cofre, e qual regra de registro/importação?
4. Validar nomes, workspace vazio/inicial, seleção, configurações e exclusão. Onde persistir tema não sensível? Como separar settings internos e globais?
5. Qual contrato de workers, cancelamento cooperativo, estado após timeout e prioridade de lock? Como app integra WTS/suspend/retorno/saída?
6. Confirmar Iced/Windows/toolchain/feature gates em MA-FND-004, sem exigir integração direta GUI/02.

### Para 02 — Cryptography & Storage (Direção encaminhar)
1. Definir ownership e envio/limpeza de senha e chave de recuperação, incluindo revisão de widget/clipboard, material de apresentação da chave, confirmação e retomada sem exposição indevida.
2. Definir estados de lock durante KDF, backup, gravação, migração e falha de disco; quando confirmação de bloqueio é verdadeira? Como tratar interrupção na suspensão?
3. Quais categorias de erro e detalhes públicos distinguem falhas sem oráculo de senha/integridade? Quais são retryable e quais exigem reconciliação?
4. Especificar backup quando bloqueado/fechado, escopo de verificação, retenção, formato, destinos e credenciais antigas.
5. Definir recuperação atômica, política de rotação/reautenticação e identificação da cópia restaurada; quais condições exigem confirmação destrutiva? Como o original permanece intacto?
6. Aprovar limites de dados de recuperação entregues ao GUI e garantir que chave de dados jamais atravesse contrato visual.

### Para 00 — General Direction
Status: **especificação entregue — aguardando revisão**. Solicitação: incorporar esta R01 à revisão MA-FND-004 junto das propostas de MA-FND-001/002, encaminhar questões aos departamentos e resolver GUI-P01…P14 com Koda. Pontos que impedem aprovação de implementação sem contrato: bloqueio e revogação, operações em curso/cancelamento, ciclo de credencial/chave, metadados públicos, backup/restauração e compatibilidade de Iced/Windows com UIA. Aparência, tokens e idioma são recomendações e não decisões já homologadas. Preservar tarefas bloqueadas até autorização específica.

Arquivos a atualizar **somente após revisão/aprovação e autorização apropriada**:

| Arquivo | Proposta de atualização | Coordenação |
|---|---|---|
| docs/DESIGN_SYSTEM.md | Tokens, componentes, escala, navegação, temas, idioma e acessibilidade aprovados | 03 + 00 |
| docs/CONTRACTS.md | Semântica de sessão, lifecycle, operações, eventos, erros e credenciais | 01 + 02 + 03 |
| docs/ARCHITECTURE.md | Fronteiras da GUI, worker/adaptador Windows e fluxo de dependência | 01 + 03 |
| docs/PRODUCT.md | Fluxos e limites finais do Foundation | 00 |
| docs/SECURITY.md / THREAT_MODEL.md | Barreira visual, clipboard, lock, SO, risco residual e sentinelas | 02 + 01 + 03 |
| docs/RECOVERY.md / STORAGE_FORMAT.md | Estados de backup/restauração/credencial e exposição permitida | 02 |
| docs/VALIDATION.md | Matriz e gates aprovados | 00 + departamentos |
| docs/DECISIONS.md / docs/TASKS.md / docs/ROADMAP.md | IDs, decisões/estado reais, dependências | 00 |
| README.md / CHANGELOG.md / CONTRIBUTING.md | Revisão e informações de release conforme autorização | 00 |
| assets/THIRD_PARTY_NOTICES.md | Inventário dos ativos selecionados | 03 + 00 |
| crates/gui/, assets/ e manifests | Implementação futura em MA-FND-008 após aprovação; mudanças de dependência coordenadas | 03 + 01 |

## 15. Referências e limitações

Fontes internas: seção 1.1, baseline V0.0.1 com ordem de 09/12/2026. Fontes técnicas consultadas em **09/12/2026**. Documentação não prova comportamento executado em projeto Windows. Versões e URLs abaixo se referem a evidência documental, não dependências instaladas ou ativos incorporados.

- [R1] Iced 0.14.0, publicação 07/12/2025; documentação da crate: https://docs.rs/crate/iced/0.14.0 ; Program/estado/eventos e escala: https://docs.rs/iced/latest/iced/trait.Program.html (página consultada em versão 0.14.0); Task/perform/abortable: https://docs.rs/iced/0.14.0/iced/struct.Task.html .
- [R2] Iced 0.14.0, system theme e theme_changes: https://docs.rs/iced/0.14.0/iced/system/index.html ; widget TextInput/secure e entradas: https://docs.rs/iced/latest/iced/widget/text_input/struct.TextInput.html (página consultada em versão 0.14.0). Mascaramento não é garantia de zeroização.
- [R3] Microsoft Learn, Win32 WM_DPICHANGED: https://learn.microsoft.com/en-us/windows/desktop/hidpi/wm-dpichanged ; Windows.UI.ViewManagement UISettings.ColorValuesChanged: https://learn.microsoft.com/en-us/uwp/api/windows.ui.viewmanagement.uisettings.colorvalueschanged?view=winrt-28000 (referência dessa projeção; alvo Windows SDK a definir). Documentos contínuos, sem versão do projeto fixada.
- [R4] Microsoft Learn, Win32 PBT_APMSUSPEND: https://learn.microsoft.com/en-us/windows/win32/power/pbt-apmsuspend ; mensagens de energia: https://learn.microsoft.com/en-us/windows/win32/power/wm-powerbroadcast-messages ; WM_WTSSESSION_CHANGE: https://learn.microsoft.com/en-us/windows/win32/termserv/wm-wtssession-change . Eventos SO são candidatos à integração, não recepção verificada.
- [R5] W3C WCAG 2.2, contraste textual: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html ; contraste não textual (SC 1.4.11): https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast?code=xxx ; WCAG2ICT, Group Note (orientação de aplicação fora da Web): https://www.w3.org/TR/wcag2ict/ . Referência de critérios para desktop, não certificação.
- [R6] Microsoft Learn, UI Automation Overview (Win32): https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-uiautomationoverview . Testes com Narrador/Inspect não executados.
- [R7] Microsoft Support, Using the clipboard (Windows 10/11): https://support.microsoft.com/en-us/windows/apps/using-the-clipboard . Histórico e sincronização possíveis sob configuração do usuário/Windows; risco residual.
- [R8] Inter, SIL OFL 1.1, texto de licença no upstream master (sem tag de ativo aprovada): https://github.com/rsms/inter/blob/master/LICENSE.txt ; notas de fonte e nomes reservados: https://github.com/rsms/inter/ .
- [R9] Lucide, arquivo LICENSE da branch main (versão/tag de ativo a decidir), ISC e MIT em ícones derivados identificados: https://github.com/lucide-icons/lucide/blob/main/LICENSE .

**Reprodução do cálculo documental de contraste:** para cada componente sRGB de 0 a 255, dividir por 255; linearizar em c/12,92 se c ≤ 0,04045, senão ((c+0,055)/1,055)^2,4; aplicar pesos da seção 6.1, razão dos pares e mínimo entre três fundos. A checagem foi feita numericamente; nenhum teste de GUI/Windows/segurança foi realizado.

## 16. Registro de entrega

- Arquivo criado: MA-FND-003-R01-GUI.md (único entregável, Markdown autocontido). Nenhum arquivo do projeto de referência modificado.
- Ações efetivamente executadas: leitura da ordem e extração local do ZIP atualizado; leitura da documentação e manifests de referência; consulta documental web às fontes indicadas, cálculo numérico de contraste dos tokens propostos e revisão documental do relatório. Não houve instalação, alteração de manifesto, geração de código da aplicação, cargo fmt/check/clippy/build/test, testes de segurança ou execução em Windows.
- Limitações: contratos e resultados finais dos outros dois departamentos não foram fornecidos nesta conversa; versões Windows, dependências, políticas, elementos gráficos finais, capacidade de UIA e integração real continuam pendentes. O resultado é uma especificação, sem protótipo executável e sem homologação.
- Próximo marco: 00 revisa as entregas MA-FND-001 a 003 no escopo MA-FND-004; qualquer implementação futura exige autorização específica.

**Estado final: especificação entregue — aguardando revisão.**
