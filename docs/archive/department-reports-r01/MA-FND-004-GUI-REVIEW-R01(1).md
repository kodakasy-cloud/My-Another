# MY ANOTHER — MA-FND-004-GUI-REVIEW-R01
## Parecer integrado — 03 — GUI & User Experience

| Campo | Registro |
|---|---|
| Emissor do parecer | 03 — GUI & User Experience |
| Destinatário | 00 — General Direction |
| Referência | MA-FND-004 — revisão integrada |
| Revisão | R01 |
| Data | 09/12/2026 |
| Alvo | V0.1.0 Foundation |
| Estado | **Parecer entregue — aguardando homologação da Direção Geral** |
| Natureza | Revisão documental; não autoriza implementação |

## 1. Resumo e parecer

**Favorável à arquitetura e aos princípios de segurança, condicionado à resolução das incompatibilidades contratuais desta revisão. Não recomendar homologação incondicional nem início de MA-FND-008.**

As três especificações convergem em monólito modular, GUI consumidora do Core, cofre independente, uma sessão de trabalho ativa, operações assíncronas serializadas, bloqueio visual imediato, persistência cifrada, recuperação offline e Adaptive. A divergência mais importante não é estética: é o mecanismo de entrega e confirmação da credencial de recuperação. Outros pontos críticos são publicação do cofre somente após a guarda, encerramento em curso, restauração com novas credenciais e distinção entre identidade e caminho.

A recomendação é manter a segurança como autoridade e adaptar o fluxo visual a ela, sem exigir do usuário conhecimentos de criptografia, formatos internos ou transações. A GUI deve falar em **cofre, senha, chave de recuperação, pasta, cópia de segurança e confirmação**, não em RK, KEK, MAC ou SQLCipher durante o uso normal.

### 1.1 Fontes examinadas e limites

Documentos R01 recuperados pelas respectivas identidades, versão documental 0, datados de 09/12/2026, lidos para esta revisão:
- **A:** MA-FND-001-R01-ARCHITECTURE.md — 01. Seções principais: §§2.3, 3, 4, 5, 6, 7 e 10.2.
- **S:** MA-FND-002-R01-SECURITY.md — 02. Seções principais: §§4, 5, 6, 7, 8, 9 e 12.
- **G:** MA-FND-003-R01-GUI.md — 03. Seções principais: §§3–9, 12–14; wireframes WF-01…11.
- Ordem de revisão integrada MA-FND-004, fornecida pela Direção nesta conversa.

As referências abreviadas A/S/G remetem às seções dos documentos acima. A revisão usa as propostas neles registradas, não assume que já sejam contratos aprovados. Mantêm-se MA-DEC-001…009 e o limite Foundation. Não houve pesquisa técnica nova, teste em Windows, build, benchmark, teste criptográfico ou de usabilidade nesta etapa; preços, versões e capacidades das dependências não foram novamente verificados. Não houve alterações nos originais, instalação nem código funcional.

### 1.2 Classificação

- **B — bloqueador de contrato:** resolver antes de homologar contratos e autorizar implementação correspondente.
- **A — alta:** resolver comportamento e critérios de aceite antes da implementação integrada.
- **M — moderada:** resolver no fechamento do escopo visual, sem ampliar o Foundation.
- **C — convergente:** manter, explicitar no contrato e verificar futuramente.

IDs REV-GUI são identificadores de propostas/revisões, não novos MA-DEC oficiais.

## 2. Matriz de compatibilidade e correções necessárias

| ID | Prioridade | Evidência e confronto | Correção recomendada | Responsável |
|---|---|---|---|---|
| REV-GUI-01 | B | A §5.4 favorece entrega local protegida sem bytes da chave gerada na GUI, proíbe presumir exceção; S §§4.2–4.3,7 prevê exibição restrita e reentrada; G WF-02/§5.1 prevê apresentação transitória e confirmação, sem fixar mecanismo. | Aprovar uma política explícita de provisionamento (seção 3); não usar DTO/evento genérico, não apresentar chave de dados. | 00/01/02/03 |
| REV-GUI-02 | B | S §4.3 exige guarda antes de publicação; A §5.4 admite estado de provisionamento incompleto/retomada protegida, A §6.2 prevê sessão após commit; G WF-02 menciona cofre recuperável e tela de desbloqueio. | Definir protocolo de criação efetivamente bifásico, terminal de guarda e estado após interrupção. Nunca cadastrar incompleto como cofre pronto. | 01/02 |
| REV-GUI-03 | A | G WF-01 sugere biblioteca com aliases; A §4.3 recomenda nenhum histórico persistido padrão; S §§5.1,9 SEC-P11 permite índice opt-in. | Tela inicial sem catálogo por padrão, referências consentidas opcionais, limpeza do histórico sem apagar dados. | 00/01/03 |
| REV-GUI-04 | A | G WF-03 permite arquivo/pasta, S §5.1 recomenda cofre em diretório .myanother e backup em arquivo distinto; A §§4.1,5.2 distingue locator e identidade. | Seletores separados, pasta de cofre inteira, arquivo de backup separado, paths e validações sob Core/02. Não abrir DB interno. | 01/02/03 |
| REV-GUI-05 | A | A §4.2 recomenda workspace Principal atômico e invariantemente pelo menos um; G WF-05 prevê vazio legítimo. | Criar Principal no commit se aprovado; vazio real inesperado após abertura exige reconsulta/reconciliação, não formulário para reparar. | 00/01 |
| REV-GUI-06 | M | A §4.2 propõe excluir workspace vazio e não último; G WF-05 omite exclusão até aprovação. | Continuar ocultando até decisão; se aprovada, confirmação e revisão esperada, fallback de seleção atômico. | 00/01/03 |
| REV-GUI-07 | A | A/S propostas de senha coincidem, mas contagem Unicode pendente; G delega requisitos. | Definir escalares Unicode, 12 mínimo e 1024 bytes máximo candidatos para criação/troca, não normalizar; autenticar credenciais históricas sob regra do formato correspondente. | 01/02/03 |
| REV-GUI-08 | B | A §5.1 atribui CommandId ao coordenador; G §7.2 registra ID ao enviar, S §7 usa operation_id/epoch. | Distinguir nonce de correlação UI opcional de ID autoritativo emitido/aceito pelo Core; terminal e revisão ordenados. Debater confirmação de aceitação e corrida com lock. | 01/03 |
| REV-GUI-09 | B | A §§6.2–6.3 e S §5.4 revogam antes de fechamento; G §5 concorda, mas estado visual não deve conflar shielding com lock real. | Controle prioritário, geração revogada e barreira neutra; confirmação de recursos apenas pelo Core; 5s de drenagem candidato, não prazo de segurança garantido. | 01/02/03 |
| REV-GUI-10 | B | A §§5.1–5.2,6.3 e S §7 exigem terminal/reconciliação; G admite cancelamento e atraso. | Cancelamento por fase; commit não cancelável, cancelamento tardio não desfaz efeito; resultado incerto oculta e bloqueia mutações até reconciliação. | 01/02/03 |
| REV-GUI-11 | A | A §6.4 retém lease enquanto Locked/Unlocked, S §4.3 deixa retenção pendente. | Reter lease sem segredo enquanto cofre selecionado/bloqueado; fechar libera; não forçar lock pelo arquivo marcador. Explicar diferença entre bloquear e fechar. | 00/01/02 |
| REV-GUI-12 | A | S §6.2 e A §5.4 backup automático apenas desbloqueado e elegível; G WF-09 mantém opção de backup bloqueado se autorizado. | Foundation: não executar backup automaticamente com cofre bloqueado/fechado; mostrar pendência após desbloquear, catch-up único, nenhuma senha armazenada. | 00/01/02/03 |
| REV-GUI-13 | A | S §§6.1,7 “estrutura legível” ≠ autenticado; criação publica após validação; G WF-09 permite criado ainda não verificado. | Se política S aceita, backup gerenciado só vira sucesso após verificação completa/publicação; externo existente pode estar não verificado. Não usar badge “criado” antes da confirmação de commit. | 01/02/03 |
| REV-GUI-14 | B | A §5.4 restauração exige plano/lease/confirm; S §6.3 recomenda nova RK, senha e R; G WF-10 não inclui explicitamente novas credenciais e confirmação de guarda. | Restaurar com credencial histórica para ler, nova senha/R para publicar; etapa de guarda e confirmação antes de publicação. Não ativar senha antiga por omissão. | 00/01/02/03 |
| REV-GUI-15 | B | A §4.1 adia clone independente; S §6.3 trata clone opcional e restauração com mesmo ID em destino novo; G WF-10 “cópia” pode sugerir novo cofre independente. | Distinguir restauro da mesma linhagem vs clone novo; não catalogar dois caminhos como independentes se mesmo ID. Adiar clone e substituição até critérios específicos. | 00/01/02/03 |
| REV-GUI-16 | A | S §4.3: trocar senha/R apenas reempacota raiz; backup antigo e cabeçalho anterior podem ainda permitir acesso; G WF-08 apenas menciona política histórica futura. | Textos explícitos de credencial histórica, diferença entre redefinição/rotação, recomendar backup novo verificado; sem promessa de revogação total. | 02/03 |
| REV-GUI-17 | A | A §§5.6,6.3, S §5.4 agrupam credencial/cabeçalho; G §9 pode parecer distinguir senha errada de corrupção. | Mostrar categoria conjunta quando indistinguível; só falar em integridade comprovada se 02 atestar categoria segura. Tratar falha de backup isolada diferente de comprometimento de cofre. | 01/02/03 |
| REV-GUI-18 | A | A §5.3 e G WF-07 distinguem preferência em memória e persistida; 02 veta armazenamento público de configurações internas. | Tema global, segurança/histórico internos. Fallback visual não sobrescreve configuração inválida automaticamente. Definir revisão e persistência. | 01/03 |
| REV-GUI-19 | A | A §3.1 e G §7 Iced 0.14.0 candidato; nenhum teste de acessibilidade, teclado, eventos nativos, tratamento real do campo secreto e DPI. | Gate de viabilidade Windows, UIA, clipboard, renderer e MSRV com features efetivas; não deduzir suporte da API. | 01/03 |
| REV-GUI-20 | M | S §5.2 rejeita NTFS não local/rede/diretórios sincronizados conhecidos; G não detalhava escolha de pasta e limites. | Explicar restrições antes de escolher; sugerir pasta local compatível sem inferir localização real; validar backend e evitar caminhos de sincronização. | 02/03 |
| REV-GUI-21 | A | A §5.4, S §6.2 retenção condicionada a verificação, manuais/pré-migração protegidos; G WF-09 resumo genérico. | Mostrar proteção/retenção e motivo da pendência; confirmação para exclusão manual autorizada; não prometer 24h de proteção. | 00/01/02/03 |
| REV-GUI-22 | C | G §6 Adaptive, A §4.2 configuração inválida fallback, S sem conflito de paleta. | Preservar tema claro/escuro/Auto/destaque validado e alertas acessíveis; não confundir aparência com autorização. | 03 |

Nenhuma correção acima está aplicada aos documentos oficiais. B exige decisão registrada antes da homologação contratual; A exige contrato ou critério objetivo aprovado; C não equivale a teste aprovado.

## 3. Decisão prioritária: entrega e guarda da chave de recuperação

### 3.1 Alternativas confrontadas

| Alternativa | Benefício | Risco/condição |
|---|---|---|
| A — mecanismo de entrega local protegido sem renderizar bytes na GUI convencional (A §5.4) | Reduz cópias na camada visual. | Formato de artefato, ACL, credencial independente, recuperação em outro PC e teste de uso real ainda não definidos. Pode criar uma terceira credencial e dificuldade desnecessária; não resolver com arquivo em claro ou dependência da conta Windows. |
| B — canal controlado de apresentação única + redigitação (S §§4.2,7 e G §5.1, ajustada) | Usuário guarda uma credencial humana offline, independente de dispositivo/conta. Redigitação prova que consegue reproduzi-la naquele momento. | Renderização, UIA, buffers e captura externa podem expor; necessita exceção explícita ao texto de A, interface especializada e validação. Não comprova conservação futura nem armazenamento separado. |
| C — checkbox simples ou cópia automática | Menos passos. | Insuficiente para demonstrar reprodução e eleva exposição por clipboard/histórico. Rejeitar como única confirmação. |

**Recomendação de 03: aprovar condicionalmente B, sem alterar o princípio de não entregar chaves de dados.** R é credencial humana de recuperação (autoridade de acesso), não RK, K-db ou KEK. O usuário precisa receber R por mecanismo local compreensível e utilizável offline. A passagem de R gerada não está autorizada pelo documento 01 atual: 00 e 01 devem aprovar explicitamente a exceção de canal efêmero, e 02 deve provar que não utiliza eventos/DTOs ordinários, logs ou estado persistente. Se B não cumprir os gates de segurança/acessibilidade, voltar à alternativa A com desenho demonstrado; não improvisar exportação em texto puro.

### 3.2 Fluxo bifásico recomendado para criação, regeneração e restauração

1. Após escolha de destino e senha validada, usuário confirma a intenção de criar/restaurar. Core inicia operação exclusiva e devolve ID. 02 prepara candidato cifrado em staging, sem divulgar sessão de leitura.
2. Estado **Preparando cofre**; KDF/I/O assíncronos, indicação indeterminada quando não há contagem real. Cancelamento conforme fase informada.
3. Core informa **Guarda de chave necessária**. Tela neutra: “Esta chave permite recuperar o acesso se você esquecer a senha. Guarde-a em local seguro e separado do cofre e das cópias de segurança. Quem a possuir pode recuperar o acesso.”
4. Apresentação deliberada em superfície dedicada; fonte legível, grupos de caracteres e orientação de transcrição conforme codificação de 02. Não exibir na mesma tela os campos da senha; sem clipboard automático/ações copiar/cortar, impressão ou exportação sem política aprovada. Não incluir chave em título, live region, tooltips, toast ou nomes acessíveis persistentes. Acessibilidade: oferecer leitura explícita e controlada mediante ação consciente, privacidade anunciada e alternativa segura de entrega se necessário; não excluir usuários que dependem de leitor de tela.
5. Ao avançar, a chave deixa de ser visível; limpar render/formulários de exibição. Redigitar em campo mascarado a credencial completa. A GUI não lê folha/pasta do usuário e não compara por conta própria o segredo gerado. 02 valida a redigitação pelo canal restrito e retorna apenas confirmação ou rejeição sanitizada. Normalização de separadores/caixa da R depende do formato canônico definido em S §4.2; senha não recebe esse tratamento.
6. Confirmação de guarda: marcar “Confirmei que guardei a chave em local seguro, separado do cofre e do backup.” Só habilitar concluir após retorno positivo da reentrada e confirmação explícita. O app comprova reprodução, **não** comprova local físico, conservação ou segurança da guarda.
7. Core inicia publicação somente após a condição de guarda aprovada, verifica candidato e estado durável. Durante commit, não habilitar Cancelar destrutivo nem prometer rollback. Sucesso somente após confirmação.
8. Criação normal, com nenhuma revogação/cancelamento tardio: seguir contrato A recomendado, entrar no workspace inicial somente com sessão autenticada do Core. Não forçar segunda senha após criação se sessão garantida. Se ocorreu lock durante a criação, chegar a Locked/NoVault conforme efeito real; não reabrir por resposta tardia. Para restauração/recuperação recomendar permanecer bloqueado e autenticar explicitamente com nova senha.

### 3.3 Interrupção e falhas

| Cenário | Resposta recomendada |
|---|---|
| Cancelamento antes da publicação | Revogar capacidade de criação, ocultar chave e limpar campos; aguardar terminal; 02 limpa/quarentena apenas staging identificado. Nenhuma entrada pronta. |
| Erro ao apresentar/reintroduzir R | “Não foi possível confirmar a chave. Confira os caracteres ou reinicie esta etapa pelo fluxo seguro.” Sem revelar caracteres errados nem salvar R. 02 define limite de tentativas, eventual regeneração e invalidação. |
| Perda de foco, troca de tela, suspensão/lock | Ocultar imediatamente chave, limpar buffers UI, invalidar apresentação e operação se política exigir. Nunca repetir a mesma exposição automaticamente. Retomar somente por procedimento autorizado com reautenticação/geração segura. |
| Crash antes de publicar | Staging isolado, não catalogado como pronto; inspeção de 02 define descartar, preservar ou retomar. Não prometer que a mesma R está disponível. |
| Crash/erro após publicação porém antes de confirmar na tela | Estado de resultado incerto, reconciliação autenticada; não recriar nem regenerar automaticamente. Só registrar sucesso após verificar estado real. |
| Regeneração de R/rotação/restore falhou | Preservar credencial ativa anterior quando transação não publicou; se incerto, recuperação explícita. Não prometer que versão antiga ou nova funciona sem verificar. |
| Guarda não comprovada | Não usar badge “Recuperação configurada”. Preferência de 03: não publicar candidato novo; se 00 aceitar retomada especial de publicação incompleta, tela isolada com status real e política de reautenticação/provisionamento, nunca cofre comum. |

**Contrato pendente essencial:** identificação e duração da autorização para entrega/confirmar guarda; responsável pela comparação; cancelamento/timeout; limpeza da UI e do worker; tratamento de sessão revogada; estado de publicação; política de regeneração/reemissão; UIA e acessibilidade; proibição de backup contendo R em plaintext. O fluxo de A ainda não fornece formato validado de artefato independente. 02 deve especificar viabilidade de B ou alternativa segura antes de MA-FND-008.

## 4. Fluxos corrigidos para Foundation

Os fluxos são propostas de revisão, sem implementação. Ações internas não são permitidas sem capacidade atual; nome/caminho não autentica.

### 4.1 FL-01 — Primeira abertura e seleção de cofre

| Região | Conteúdo sugerido |
|---|---|
| Cabeçalho | My Another · Aparência · Ajuda |
| Estado padrão (sem histórico) | “Abra um cofre neste computador ou crie um novo.” |
| Ações | Criar cofre · Abrir pasta de cofre · Restaurar backup |
| Preferência opcional | “Lembrar localização neste computador” desmarcada inicialmente |
| Se houver referências autorizadas | Alias público informado ou rótulo neutro; Abrir · Localizar novamente · Remover referência |
| Privacidade | “As localizações lembradas podem ser vistas por quem acessa as configurações locais. Não são nomes privados do cofre.” |

A interface não afirma “nenhum cofre existente” quando o catálogo está desativado ou vazio: significa apenas nenhuma referência lembrada. Em erro de catálogo, exibir aviso e manter os seletores disponíveis; não criar novo cofre para substituir um perdido. Limpar referências nunca exclui pastas. Remover referência exige confirmação simples da intenção, não senha; se cofre estiver selecionado, fechar primeiro conforme política. Permitir seleção local momentânea sem persistir histórico.

### 4.2 FL-02 — Criar cofre em diretório (S §5.1)

1. Nome **privado** do cofre + seleção de pasta pai local; alias público opcional em campo separado, não derivado do nome privado por padrão.
2. Core sugere/cria destino exclusivo com nome neutro ou rótulo explicitamente público, extensão candidata .myanother. Mostra apenas destino escolhido necessário à ação. Não construir path a partir do nome interno. Não selecionar diretório do executável automaticamente.
3. Antes de credenciais, validar destino novo, local autorizado e espaço conforme 02. Se pasta já existe, orientar abrir existente ou escolher outro destino; nunca sobrescrever.
4. Criar senha e confirmar; regras da seção 5. Processar e executar guarda conforme seção 3.
5. Após commit e sessão válida: workspace Principal (proposta A), ambiente protegido. Caso lock/fechamento, seguir terminal.
6. O seletor e revisão explicam: “O cofre é uma pasta com vários arquivos protegidos. Para levar seus dados a outro computador, prefira criar um backup pelo aplicativo. Não mova arquivos internos separadamente.”

### 4.3 FL-03 — Abrir pasta existente, desbloquear, trocar

- “Abrir pasta de cofre” seleciona **a própria pasta** .myanother (extensão candidata), não o arquivo vault.db, active.meta ou um .myanother-backup. Backend verifica layout, identidade física, alias/reparse points, compatibilidade e exclusividade; probe pré-auth é descritor técnico não confiável, não abre sessão.
- Após abrir com lease, estado Locked; campo senha mascarada, Entrar/Desbloquear, Recuperar acesso, Fechar cofre. Não mostrar nome interno, workspace, backup ou data privada.
- Se usuário selecionar pasta pai ou componente interno, orientar selecionar pasta de cofre inteira; não procurar recursivamente/importar automaticamente. Backup entra no fluxo próprio, não vira DB ativo.
- Se mover/renomear pasta, referência antiga indisponível → “Localizar novamente”. Identidade/versão devem ser verificadas pelo Core/02; não confiar em UUID pré-auth ou path textual. Caminho duplicado: tratar como mesmo locator se confirmado, não novo cofre.
- Restrição proposta: cofre ativo em NTFS local, sem rede e pastas sincronizadas conhecidas; selecionar alternativa local indicada em texto, sem prometer detectar todo sync. Backup em mídias homologadas, separadamente.
- Ao trocar A→B, escolher apenas locator pretendido, não pedir senha de B enquanto A encerra. Ocultar A, revogar sessão, fechar lease e confirmar; só depois abrir B e pedir credencial. Falha de A cancela troca; falha de B permanece sem sessão. Segunda instância informa app já aberto, não recomenda apagar lock.
- Bloquear = manter cofre selecionado sem capacidade/chaves ativas; fechar = liberar recursos e retornar à tela inicial (retenção de lease enquanto bloqueado proposta).
- Alteração externa/cofre sumiu/commit incerto: não criar arquivo vazio; proteção visual e reconciliação conforme Core.

### 4.4 FL-04 — Workspaces/configurações

A §4.2 propõe um workspace inicial padrão “Principal”, criado no mesmo commit; aceitar condicionado à decisão de 00. Nome do workspace permanece interno, sem tradução automática após criação. Workspace não é outro cofre nem exige outra senha. Listas podem mostrar Loading e erro; “vazio” só se produto aprovar possibilidade legítima (se invariant obrigatória, vazio após carga indica estado a verificar). Seleção/renomeação somente após resultado e revisão. Se exclusão de workspace vazio e não último for homologada, apresentar nome apenas na sessão ativa, descrição “Remover espaço vazio”, confirmação e recarregar em conflito; sem remoção em cascata ou exclusão física de cofre.

Aparência disponível sem autenticação; segurança/backup/configurações de cofre somente desbloqueado. Exibir valor efetivo de configuração do Core; escolhas ainda pendentes não aparecem como toggles funcionais. Sem módulos de notas, agenda, finanças ou dashboard funcional. Em preferência pública inválida, fallback seguro em memória + aviso, salvar só com decisão explícita. Contrastes de G §6.1 permanecem cálculo documental, não homologação visual.

### 4.5 FL-05 — Bloqueio, falha e fechamento

```mermaid
flowchart TD
 A[Pedido manual ou evento do sistema] --> B[Ocultar conteúdo e revogar sessão]
 B --> C[Aguardar encerramento seguro]
 C --> D{Core confirmou?}
 D -->|Sim| E[Cofre bloqueado ou fechado]
 D -->|Não ou incerto| F[Proteção visual ativa]
 F --> G[Repetir bloqueio ou reconciliar]
 G --> C
```

A tela neutra nasce no próprio evento de UI/sistema, não após resposta do worker. Descarta modelos/render/diálogos/toasts, campo secreto, preview, seleção e árvore acessível; elimina título sensível e cancela atualizações protegidas. Core revoga autorização, cancela fila sensível, drena fase segura; worker fecha conexão/handles e descarta recursos sob seu controle. A GUI **não** decide que recursos foram limpos. Lock sem segredo pode reter lease se P11 aprovado. Durante falha, não voltar à sessão antiga nem abrir B. Ações de aparência podem permanecer apenas se não interferirem na recuperação. Timeout candidato 5s de drenagem provoca mensagem, não garantia de término nem morte de worker.

Gatilhos candidatos convergentes: manual em toda superfície protegida (Ctrl+L a testar), inatividade de interação humana válida dentro do app 5 minutos, troca/fechamento, bloqueio/logoff da sessão Windows e suspensão/hibernação, retorno incerto. Backup/atividade automática não reiniciam contador. Minimizar/perder foco: recomendar manter timer (ocultar revelação de segredo imediatamente) em vez de lock instantâneo por cada janela de diálogo; opção de lock imediato só se aprovada. Para retorno do SO, nunca auto-unlock. No shutdown, ocultar, aguardar terminal quando possível, não depender de callback sob interrupção abrupta. A escolha de encerramento emergencial pertence ao Core/Direção: informar risco de operação incerta; não implementar botão que mate processo sem contrato.

### 4.6 FL-06 — Backup e histórico

Painel interno:
- “Último backup verificado: [data autenticada]” ou “Nenhum backup verificado”.
- “Automático: ativo / desativado / pendente” conforme política efetiva.
- “Criar backup agora”, “Verificar backup”, “Restaurar backup” e configurações de destino.
- Histórico autenticado e rótulos de proteção (manual/pré-migração) somente autenticado.
- Estado vazio, erro de leitura e operação ocupada distintos.

Backup manual: escolher destino validado, revisar localização autorizada, avisar cópia no mesmo disco; confirmar → preparar snapshot consistente → gravar → verificar → publicar → resultado durável. S §6.1 prevê revalidação do destino após publicar: se falha, status incerto/não confirmado, não contar como válido. Não permitir sobrescrever arquivo anterior; destino indisponível ou espaço insuficiente não apaga backups existentes. Backup feito com sessão válida usa recursos do adaptador; nenhuma senha guardada na fila. Ao pedir lock, esconder histórico e cancelar antes do commit ou finalizar fase já não cancelável, sem reabrir dados; resultado público genérico somente permitido pelo contrato.

Agenda candidata 24h desde último automático verificado, apenas enquanto app executa e está desbloqueado, destino e worker disponíveis. Se desligado/bloqueado/mídia ausente: adiar, tentar uma vez quando elegível; não acordar PC, não desbloquear sozinho. S sugere backoff 15 min em falhas transitórias; exibir retry/pendência sem loop; não gerar várias execuções acumuladas. Retenção candidata união 7 dias, 4 semanas ISO, 3 meses (UTC para seleção conforme 02; mostrar horário local ao usuário com zona quando necessário), mantendo último válido e manuais/pré-migração protegidos. Poda somente após novo verificado e política autenticada; falha de poda separada de sucesso de backup. Não divulgar histórico/horário de cofre bloqueado. Se o usuário nunca desbloqueia, não há garantia de backup a cada 24h nem RPO garantido.

Rótulos de verificação (não apenas uma cor):

| Estado confirmado pelo Core | Texto e ação |
|---|---|
| Arquivo selecionado/externo existente | “Backup encontrado — ainda não verificado.” |
| Estrutura delimitada legível sem credencial | “Formato reconhecido — conteúdo ainda não autenticado.” |
| Verificando com credencial do snapshot | “Verificando conteúdo e integridade…”; progresso real ou indeterminado |
| Autenticado, integridade e SQL/identidade confirmados no nível exigido por 02 | “Backup verificado”; detalhe de escopo e data autenticada; não promete restauração futura absoluta |
| Candidato incompleto ou publicação incerta | “Backup não confirmado”; não oferecer como válido, reconciliar |
| Falhou/indisponível | “Não foi possível verificar este backup”; preservar e tentar origem/credencial conforme categoria |
| Restore confirmado | “Restauração concluída”; distinto de verificado |

Se o contrato final permitir backup publicado mas não verificado, é uma classe não verificada, não deve entrar na retenção como válido. Recomendação integrada: publicação gerenciada exige verificação completa, não manter esse estado como sucesso normal. Em lista externa, data/ID/cabeçalho antes de credencial são informações não autenticadas, não prometer identidade.

### 4.7 FL-07 — Restaurar dados (novo local por padrão)

```mermaid
flowchart TD
 A[Selecionar arquivo de backup] --> B[Verificar credencial histórica]
 B --> C[Mostrar resumo autenticado]
 C --> D[Escolher nova pasta]
 D --> E[Definir novas credenciais e confirmar guarda]
 E --> F[Revisar e publicar candidato]
 F --> G[Desbloquear cofre restaurado]
```

1. Ação pública “Restaurar backup”, selecionar arquivo candidato .myanother-backup, sem ler conteúdo privado antes de autenticação. Probe de formato seguro; erro nunca reparado automaticamente.
2. Pedir “Senha ou chave de recuperação **deste backup**”. Explicar que pode ser diferente da senha atual. Verificar completamente integridade/identidade/MAC/SQL por 02 antes de mostrar data autenticada. Não usar credenciais em sequência automática.
3. Mostrar resumo de snapshot autenticado (mínimo necessário, não abrir ambiente de leitura), data, compatibilidade, que mudanças posteriores não estarão na cópia restabelecida. Se lock/suspensão, esconder resumo e invalidar plano/capacidade.
4. Escolher pasta nova vazia, validada por 02, com volume/espaço suficientes para staging e nova geração. Core verifica conflitos físicos e lógicos; plano efêmero associado a origem/destino/revisão/exclusividade e prazo. Validar novamente no commit. Nunca reutilizar plano após trocar alvo/sessão.
5. Definir nova senha e confirmar. Recomendar nova raiz e nova R gerada/guardada conforme seção 3 e S §6.3. Senha histórica serve apenas para ler origem; preservação exata de credenciais antigas é alternativa que requer autorização explícita. Não exibir opção de reusar silenciosamente a antiga.
6. Revisão final “Restaurar dados desta data em nova pasta. O backup original não será alterado. Alterações posteriores não estarão nesta restauração. Você usará a nova senha e a nova chave para este cofre restaurado.” Confirmar explicitamente; sem prometer preservação se backend já sinaliza estado incerto.
7. Criar candidato cifrado, validar inteiro, publicar sem sobrescrever; aguardar resultado autoritativo. Se erro, preservar origem e orientar; se resultado incerto, reconciliação, nunca repetir às cegas. Após confirmado, entrar em Locked e solicitar nova senha.
8. Identidade: uma pasta restaurada com mesmo VaultId é continuação da linhagem, não clone independente. Se cofre original de mesmo ID é conhecido, não registrar ambos como dois cofres ativos. Sem prova de que não há cópia externa, explicar limite. Recomendar novo local como recuperação de cofre perdido/indisponível, não duplicação. Se conflito com cofre existente, voltar à Direção para política ou escolher operação já aprovada; não contornar mudando nome de pasta.
9. Recomendar gerar novo backup verificado após restauração e guardar credencial nova separadamente. Backup histórico mantém sua própria credencial.

**Substituição existente:** manter fora do fluxo padrão Foundation até aprovação de 00/01/02 e evidência futura de troca segura. Se aprovada excepcionalmente: fechar alvo, obter lease, reautenticar alvo íntegro, verificar backup do alvo e identidade, confirmar risco explícito com ação destrutiva separada, validar candidato e preservar original/geração recuperável. Se alvo corrompido/inacessível, preferir recuperação separada, jamais sobrescrever só porque não autentica. Se protocolo não oferece preservação verificável, modo não aparece. Clone independente novo ID/raiz e recriptografia deve ser adiado (alternativa S, A não exige); em nenhum caso a GUI cria ID ou manipula dados cifrados.

### 4.8 FL-08 — Recuperar acesso sem restaurar conteúdo

No cofre fechado/bloqueado e lease exclusivo:
1. “Esqueci a senha — Recuperar acesso” → explicar que a chave do cofre autoriza nova senha, **não recupera arquivos perdidos nem retorna ao passado**.
2. Pedir R e nova senha/confirmar. Recomendar comando único de vida curta para reduzir autorização intermediária; caso 01/02 optem duas etapas, entregar handle efêmero escopado e revogável, não sessão de leitura. Reentrada de nova senha validada pelo contrato, não persistida pela GUI.
3. Confirmação explícita de redefinição; worker valida credencial, cabeçalho, integridade necessária e publica envelope. Cancelamento só antes da fase irreversível.
4. Sucesso confirmado → manter bloqueado, “Senha alterada. Desbloqueie com a nova senha.” R permanece válida se não foi regenerada. Se falha, não alterar cofre válido ou alegar preservação sem confirmação; tratar commit incerto pela via segura.
5. Se não possuir nenhuma credencial válida, orientar procurar guarda anterior/backup com credencial histórica válida; sem promessa de suporte universal, upload ou recuperação por email. Sem arquivos de dados/backup, possuir R não recria dados perdidos.

Troca de senha normal requer reautenticação atual e nova senha. Regenerar R e rotação de raiz são operações diferentes, condicionadas ao escopo e contrato; não apresentar “revogar tudo” após simples mudança de senha.

## 5. Política de credenciais, textos e entendimento por leigos

### 5.1 Entrada de senha/R

Proposta para 00 aprovar com 02: senha de criação/troca com mínimo 12 caracteres Unicode escalares e máximo 1024 bytes UTF-8 (candidatos S §4.2, A §4.2), apoiar frase longa e exclusiva. Não proibir colagem deliberada por gerenciador, não aplicar trim/NFC/case folding/truncamento à senha. Contagem precisa e mensagem quando exceder limite de bytes; UI pode validar formato localmente, Core valida de novo; regra de autenticação e compatibilidade histórica do backend não deve ser confundida com regra de criação atual. Sem medidor de força fingindo garantia; orientar frase e não exigir composição artificial não aprovada.

Mascarar por padrão, “Mostrar senha” explícito com aviso e ocultação em sair, perda de foco, submit, lock e suspend. Não persistir senha, autofill lembrado, duplicar em snapshots, mensagens com Debug/Clone irrestrito ou logs. Transferir por canal de propriedade definida, limpar UI no submit, descartar confirmação transitória. 02 revisa buffers, cópias de Iced/IME/FFI e descarte; Iced 0.14.0 é candidato e mascaramento não demonstra zeroização. Permitir colagem explicitamente solicitada, desabilitar copiar/cortar do secret field onde comprovado, nenhuma cópia automática de R; não monitorar nem apagar clipboard global, histórico/sync fora da garantia. Segredo de teste apenas sintético.

Cooldown candidato S §4.2: 1s após terceira falha de credencial, aumenta até 30s, reset ao sucesso; não contar I/O. Renderizar contagem somente se Core fornece prazo/estado; permitir Voltar/Fechar, não bloqueio permanente. Não alegar proteção contra tentativas offline.

### 5.2 Microcopy recomendada

| Evento | Texto para usuário |
|---|---|
| Autenticação indeterminada | Não foi possível autenticar este cofre. Confira a credencial ou verifique se escolheu o cofre correto. |
| Chave do backup | Use a senha ou a chave de recuperação que era válida quando este backup foi criado. |
| Integridade comprovadamente falhou | Não foi possível confirmar a integridade deste arquivo. Preserve o original e verifique uma cópia de segurança. |
| Pasta inválida | Selecione a pasta inteira do cofre, e não um dos arquivos dentro dela. |
| Local incompatível | Este local não é aceito para cofres ativos. Escolha uma pasta local compatível neste computador. |
| Outra instância/lease | O cofre está em uso ou não pôde obter acesso exclusivo. Feche a outra sessão com segurança e tente novamente. |
| Lock pedido | Ocultando informações e encerrando o acesso… |
| Fase não cancelável | Estamos finalizando esta operação. Aguarde; não é possível cancelá-la com segurança agora. |
| Lock não confirmado | O conteúdo foi ocultado, mas o bloqueio ainda não foi confirmado. Tente concluir o bloqueio. |
| Cancelamento solicitado | Solicitando cancelamento. Aguarde a confirmação. |
| Resultado incerto | Ainda não foi possível confirmar o resultado. Não repita esta operação; verifique o estado primeiro. |
| Backup pendente | O backup automático está pendente. Ele será tentado quando o cofre estiver desbloqueado e o destino estiver disponível. |
| Backup no mesmo disco | Se este disco falhar, você pode perder o cofre e esta cópia juntos. Prefira outra mídia compatível. |
| Troca de senha | Sua nova senha vale para o cofre atualizado. Backups antigos não são modificados e podem exigir a credencial antiga. |
| Suspeita de exposição | Alterar a senha não garante que cópias antigas ou chaves já obtidas deixem de funcionar. Consulte as opções de proteção e recuperação aprovadas. |
| Recuperar acesso | Redefina a senha usando a chave deste cofre. Os dados não voltam a uma data anterior. |
| Restaurar dados | Crie uma versão do cofre a partir de uma cópia de segurança. Mudanças posteriores à data do backup não estarão nela. |
| Sem backup | A chave de recuperação não recria arquivos perdidos. Para restaurar dados, é necessário um backup acessível. |
| Perda de credenciais | Sem uma credencial válida do cofre ou de um backup, talvez não seja possível recuperar os dados. |

Texto de “preservado”, “verificado”, “salvo”, “bloqueado” e “cancelado” só quando efeito correspondente confirmado. Nenhum path completo, nomes internos, stack trace, SQL/Win32 bruto, material de chave ou erro criptográfico detalhado em diagnósticos. Quando categoria não comprova distinção, usar erro conjunto (A §5.6/S §5.4). Indicação de ação segura vem do Core, e não de inferência de texto.

### 5.3 Usabilidade real a medir

- Passos numerados (Local → Senha → Guarda da chave → Concluir); botão Voltar e Cancelar quando seguro; mostrar somente detalhes necessários à etapa.
- Termos consistentes entre seletor, lista e ajuda: “Abrir pasta de cofre”, “Restaurar backup”, “Recuperar acesso”; nunca “Importar DB”, “chave raiz”, “descriptografar SQL”.
- Avisos perto da decisão, não pop-ups repetitivos; resumo claro antes do commit e consequências sem alarmismo. Ações destrutivas separadas, foco inicial em Cancelar; textos suficientes sem depender de ícones/cores.
- Localização pt-BR candidata; moeda/módulos de produtividade não fazem parte da Foundation. Horários locais legíveis e zona quando pertinente; não alterar timestamps autenticados.
- Avaliar com pessoas sem conhecimento técnico, fixtures sintéticas e autorização de estudo apropriada; medir compreensão sem mostrar credenciais reais. Proposta: pelo menos 5 participantes independentes, cada um escolher corretamente recuperar acesso vs restaurar dados, explicar onde guardar R, distinguir cofre bloqueado de bloqueio não confirmado e selecionar a pasta certa; 100% nas tarefas críticas, ≥80% completam criação, backup e restauro simulado sem ajuda; corrigir e repetir se houver erro crítico. Não usar telemetria; observação consentida e anotação manual sem segredos.

## 6. Estados integrados, cancelamento e autoridade

### 6.1 Mapeamento semântico

| Estado Core candidato (A/S) | Apresentação 03 | Ações possíveis |
|---|---|---|
| NoVault | Tela pública / empty references / carregando referências | Criar, abrir, restaurar, aparência |
| Opening | Validando pasta/obtendo acesso | Cancelar se seguro; não autenticar antes do lease |
| Creating | Preparando / guarda R / publicando | Cancelar conforme fase; nenhum workspace antes do commit |
| Locked | Cofre selecionado, senha vazia | Desbloquear, recuperar, fechar |
| Unlocking | Verificando credencial | Cancelar conforme fase; sem dados |
| Unlocked + Idle | Ambiente protegido | Operações autorizadas por capacidade/revisão |
| Unlocked + Busy | Progresso por fase real, barreira se necessário | Bloquear sempre; outras ações conforme conflito |
| Restoring / Recovering | Assistente neutro, resumo autenticado limitado | Operação exclusiva, cancelamento conforme fase |
| Locking | Superfície neutra imediatamente | Aguardar; pedido idempotente de lock, sem retorno à sessão |
| Closing / Switching | Encerrando sessão e preparando troca | Aguardar; próxima senha só após fechamento |
| RecoveryRequired / FalhaDeBloqueio | Proteção visual ativa, erro sanitizado | Retry de lock, reconciliar, encerrar conforme Core |
| OutcomeUnknown / CommitUncertain | Proteção visual ativa, estado incerto | Reconciliar; nenhuma mutação normal |
| Terminating | Encerrando com segurança | Aguardar ou opção emergencial só se contrato aprovado |

Loading ≠ Empty; Busy é subestado, não segundo cofre. Falha de operação conhecida sem perda da sessão pode manter Unlocked e estado anterior; falha de integridade, revogação ou commit incerto fecha barreira. Rótulos são proposta sem fixar tipos/assinaturas.

### 6.2 Semântica de fases

| Fase informada | Botão/feedback | Invariante |
|---|---|---|
| Validação/planejamento | Cancelar se autorizado | Sem efeito publicado |
| Trabalho pré-commit reversível | Cancelar; progresso real | Solicitação cooperativa, aguardar terminal |
| CancelRequested | “Cancelando…” (não permitir nova operação conflitante) | CancelledBeforeCommit só após confirmação |
| Commit/publicação não cancelável | “Finalizando…” sem Cancelar para a operação; Bloquear continua | Lock visual independe do commit; não matar worker |
| Terminal Success tardio | Reconciliar estado sem payload protegido obsoleto | Não reativar sessão; efeito pode ter ocorrido |
| Terminal Rejected/CancelledBeforeCommit | Mensagem segura com contexto permitido | Não alegar cancelamento de efeito confirmado |
| OutcomeUnknown | Barreira fechada, “Verificar estado” | Não reenviar mutação automaticamente |

Core emite ID autoritativo quando aceita comando (01); UI pode usar token de correlação local não secreto para emparelhar aceitação e intenção; 02 recebe ID + escopo do Core. Handle de sessão não é autenticação isolada nem permissão reutilizável. Proposta de envelope: CommandId/operation_id, vault_id quando conhecido, epoch de sessão, revisão/seq, fase, cancellable, categoria terminal, autorização de UI; geração visual independente da revisão persistida. Exatamente um terminal observável por comando aceito e reconciliação após perda; não afirmar exactly-once após crash. ExpectedRevision obrigatório em comandos mutáveis sujeitos a conflito conforme 01.

Fluxo de controle: evento de revogação tem prioridade independente do filtro de rota. Dados/resultados protegidos só são aplicados se sessão + geração + revisão + rota ainda correspondem; ignorar stale visual não apaga efeito real, por isso pedir snapshot público/reconciliação sem segredo. Ação de lock não fica na fila comum. Se houve criação publicada depois de pedido de lock, registrar apenas estado público permitido, sem abrir workspace automaticamente. Cancelar Task Iced não garante rollback do worker. Core/02 mantêm autoridade de recurso, UI apenas consome.

### 6.3 Compatibilidade técnica e Adaptive

Manter 01/02/03 concordantes: GUI → Core, app compõe e integra eventos do SO, storage/recovery executam operações pesadas em worker proprietário; sem dependência GUI→SQL/crypto. Proposta de 01 de uma operação sensível ativa, até oito comandos não secretos pendentes e uma operação de backup/verificação por vez é razoável como candidato; GUI rejeita duplo submit, Core controla fila e Busy. Não acumular credenciais. Runtime único/worker dedicado a decidir após viabilidade; trabalho síncrono pesado nunca no thread visual.

Iced 0.14.0, Rust 2024, Windows 11 x64 MSVC candidatos em A §§3 e G §7; MSRV final, toolchain e renderer/features transitivos dependem revisão 01/00. A confirmação é documental: não houve prova de UIA, eventos WTS/suspend, DPI ou acesso seguro a segredos. Priorizar widgets normais com exceção necessária e autorizada para campos secretos, moldura nativa, teste com Narrador/Inspect e seletor de diretório. Se gate de acesso a credenciais, acessibilidade ou suspensão não cumprir, retornar à Direção antes de homologar a GUI.

Adaptive (MA-DEC-007) não conflita com arquitetura/segurança:
- modo Auto/Claro/Escuro, cor de destaque com contraste ≥4,5:1 para texto e ≥3:1 para elementos significativos/foco, propostas documentais G §6;
- Midnight e paleta clara candidatos; alterações não dependem do estado de cofre, mas não devem reexpor conteúdo nem construir snapshots antigos;
- alto contraste prevalece; fallback seguro em memória para erro de preferência; não reescrever automaticamente configuração inválida;
- estados Locked/Locking/RecoveryRequired visualmente distintos, rótulo + ícone, não só cor;
- layout DIP adaptativo, 100/125/150/200% de DPI, reflow, foco por teclado, redução de movimento quando aplicável;
- Segoe UI via sistema (não redistribuir sem autorização), Inter/Lucide candidatos com licenças a fixar (G §10), sem CDN ou download em runtime.

## 7. Respostas expressas às perguntas de 02

Correspondência literal de temas com **S §12 — Perguntas que 00 deve encaminhar a 03**, quatro itens. Estas respostas são recomendações, não homologação.

### 02-Q1 — Passagem de senha/R, limpeza, confirmação de guarda e clipboard
Usar comando efêmero com ownership definido por Core/02, sem Clone/Debug/Serialize genéricos; senha e R digitada mascaradas e limpas no envio/cancelar/lock; limpeza auditada de widgets/controladores. R gerada: recomendar exceção autorizada de canal dedicado de exibição única + redigitação completa validada pelo worker + confirmação explícita de guarda antes do commit, sem chave de dados. Confronto com A §5.4 exige decisão formal; alternativa entrega local protegida só depois de validar formato e uso independente. Permitir colar voluntariamente, sem cópia/corte automático ou oferecido para segredo, não manipular clipboard externo, avisar risco de histórico/sync. Redigitação não prova guarda física nem zeroização. Ver seção 3 e 5.1.

### 02-Q2 — Ocultar no lock, respostas obsoletas e não cancelável
Barreira imediata no evento de segurança, separar visual do estado real, remover payloads/views e invalidar geração. Core revoga autorização, controle prioritário fora da fila, aguarda confirmação de fechamento e limpeza sob controle. Comando de outra sessão/geração não renderiza informação; terminal com efeito real pode exigir reconciliação pública. Durante commit, mostrar “Finalizando — não cancelável” com tempo indeterminado quando necessário, Bloquear sempre disponível. Após 5s candidatos, mensagem de não confirmação, retry/reconciliação, sem matar worker ou abrir B. Ver seção 4.5 e 6.

### 02-Q3 — Recuperar acesso, restaurar conteúdo, históricos e níveis de verificação
Dois fluxos distintos: recuperar acesso redefine senha do cofre sem restaurar conteúdo; restaurar dados valida snapshot com senha/R histórica, escolhe nova pasta e novas credenciais por padrão, verifica antes de publicar. Mostrar data autenticada e mudanças posteriores ausentes. Novo backup gerenciado só é válido após verificação exigida; formato legível não é autenticação, backup verificado não equivale a restauro concluído. Troca de senha/R não modifica backups antigos, nem revoga cópias previamente comprometidas; rotação real tem outra semântica. Ver seções 4.6–4.8 e 5.

### 02-Q4 — Rótulos públicos, backup pendente, retenção, erros e substituição
03 recomenda catálogo desligado por padrão, aliases públicos opcionais mediante consentimento; nomes internos só desbloqueado, paths não em logs. Usuário ainda precisa aprovar política; não declarar aceitação em nome de Koda. Backup pendente visível apenas em sessão autorizada, agenda condicionada 24h e catch-up único, retenção 7/4/3 candidata com último válido e manuais/pré-migração protegidos. Erros sanitizados do Core com retry permitido/estado incerto, sem distinção não demonstrável de senha e integridade. Restaurar nova pasta por padrão e adiar substituição/clone até protocolo aprovado; se aprovado substituição, reautenticar alvo íntegro, verificar backup/preservação e confirmar. Ver seções 2, 4.1, 4.6, 4.7 e 5.2.

## 8. Respostas de integração para 01 (A §10.2)

| Questão encaminhada | Parecer |
|---|---|
| 01-Q1: wireframes e ausência de histórico padrão | Aceitar fluxo FL-01…08 com tela pública sem histórico persistido por padrão, aliases opt-in e estados §6.1. |
| 01-Q2: cancelável, commit, incerto, fechamento, stale | Aceitar terminal autoritativo, distinção fase cancelável, state revision/epoch, barreira e reconciliação (§6.2); ajustar CommandId autoritativo. |
| 01-Q3: Iced/features/MSRV/eventos | Iced 0.14.0 candidato, target Windows 11 x64/MSVC proposto; MSRV/renderer/features efetivos pendentes, app integra ciclo de vida, GUI theme/DPI, worker do Core §6.3; sem verificação funcional. |
| 01-Q4: segredo/guarda | Discordância formal com recomendação A de entrega protegida sem bytes na GUI tradicional; preferir canal efêmero controlado + reentrada condicionado à decisão. Nunca RK/KEK/K-db na UI. |
| 01-Q5: settings/workspace/avisos/foco | Aceitar global/interno, fallback sem sobrescrever, workspace Principal se aprovado; adiar exclusão até decisão; minimizar/perder foco mantém timeout mas oculta segredo; alto contraste e DPI conforme §6.3. |
| 01-Q6: licenças/limites | G §10 fundamenta ativos candidatos; nenhuma incorporação. UIA, clipboard, fonte do sistema e integração nativa são gates; não congelar dependências ou contratos unilateralmente. |

## 9. Contratos mínimos a fechar antes da implementação

| Contrato | Requisito para GUI | Dependência |
|---|---|---|
| Provisionamento de R | fase, autorização, canal controlado, reentrada, confirmação, retomada/invalidade, descarte | 00/01/02 |
| Criação e restauração | estado de staging/commit/publicação, sessão ao concluir, recuperação de interrupção; distinguir origem e destino | 01/02 |
| RestorePlan | identidade física, origem autenticada, revisão, modo, compatibilidade, credenciais novas, validade, confirmação, escopo | 01/02 |
| Locator e catálogo | seletor pasta/arquivo, nomes públicos opt-in, lease, conflito de ID, remoção sem apagar | 01/02 |
| Operation lifecycle | ID autoritativo, accepted, fase/cancelável, progresso, terminal, snapshot revisão, retry/unknown | 01 |
| Lock e sessão | revogação imediata, controle prioritário, fechamento confirmado/lease, falha e reconciliação | 01/02 |
| Verificação/agenda | nível estrutural/autenticado, publicação, data de referência, histórico protegido, pendência, retenção | 01/02 |
| Credenciais | validação Unicode, bytes, compatibilidade histórica, cooldown, reautenticação | 01/02 |
| Erros | categorias públicas allowlist, ação segura, retry, escopo e estado incerto | 01/02 |
| Configurações/visual | schema global, default/fallback, preferência persistida, validação de contraste, workspace invariante | 01/03 |

## 10. Riscos, mitigação e critérios de revisão futura

| Risco | Mitigação | Limite/gate |
|---|---|---|
| R perdida ou não anotada | Guarda antes de publicação e reentrada validada | Não prova guarda futura; interrupções testadas |
| Exposição no provisionamento | Canal efêmero e restrito, UIA/clipboard/renderer auditados | Captura externa e SO comprometido não eliminados |
| Usuário confunde bloquear com fechar | Rótulos explícitos e confirmação real | Falha de lock não dá acesso; lease a decidir |
| Cancelamento após ponto irreversível | Estado real, terminal/reconciliação e nenhuma repetição cega | Crash não promete exactly-once |
| Caminho revela identidade privada | Alias opt-in e diretórios neutros, sem log de caminho | Filesystem e seletor SO podem expor metadados |
| Backup falso válido | Níveis de verificação e publicação confirmada | Verificação não garante recuperação futura |
| Agenda interpretada como garantia de 24h | Pendência explícita e execução condicional | Sem serviço automático enquanto fechado |
| Restaurar reativa credenciais antigas | Nova senha/R/raiz proposta e alerta histórico | Não revoga cópias antigas; nova segurança depende de 02 |
| Restauração como clone enganoso | Mesma linhagem, não registrar independência; adiar clone | Cópias externas desconhecidas não detectáveis globalmente |
| Substituição destrutiva | Nova pasta padrão, preservação original; não oferecer sem gate | Falha física residual |
| UI inacessível ou congelada | Worker separado, DPI/teclado/UIA, benchmark futuro | APIs documentadas não são prova funcional |
| Usuário confunde ausência de histórico com perda | Texto independente do catálogo e Abrir pasta | Não procurar arquivos fora da intenção autorizada |

### 10.1 Casos novos/complementares de aceite (todos futuros)

| ID | Referências | Critério proposto |
|---|---|---|
| IR-GUI-T01 | G T02/T29; S S07 | Cancelar/crash antes e depois de guarda/publicação em cada checkpoint: nenhum incompleto visível como pronto, terminal coerente, sem falsa confirmação de recuperação. |
| IR-GUI-T02 | S S19; G T16/T25 | R gerada por canal restrito, reentrada correta/incorreta, perda de foco/lock, Narrador/Inspect, clipboard: nenhum segredo em DTO comum/log/clipboard automático, sem reexibição tardia. Avaliar acessibilidade sem sacrificar sigilo. |
| IR-GUI-T03 | A §§4.3,5.3; G T01/T27 | Primeira abertura sem catálogo persistido; opt-in explícito, alias neutro, limpar histórico não modifica cofre; nenhuma informação interna em configuração local. |
| IR-GUI-T04 | S S15/S18; G T03 | Seletor de diretório, arquivo DB/backup incorreto, destino existente, rede/junction/alias e volume inválido: sem sobrescrita; erros orientam ação segura. |
| IR-GUI-T05 | A §4.2; G T05 | Principal inicial atômico se aprovado; nome/seleção consistentes; último não apagável; vazio inesperado tratado sem reparo automático. |
| IR-GUI-T06 | A §6.3; S S16; G T17/T18 | Lock durante criação/KDF/guarda/commit/backup/restore, incluindo timeout de drenagem: primeira renderização seguinte sem conteúdo protegido, nenhuma sessão velha reativada, sem troca até confirmação. |
| IR-GUI-T07 | G T13–15; S S17 | Cancelamento em cada fase e resposta fora de ordem/duplicada: terminal fiel, nenhum efeito duplicado, nenhuma reexposição. |
| IR-GUI-T08 | S S12/S21; G T21/T22 | Verificação estrutural sem credencial nunca marcada verificada; publicação gerenciada só após cheque aprovado; falha de mídia no fim não produz falso sucesso. |
| IR-GUI-T09 | S S14; G T21 | Bloqueado/fechado, destino ausente, relógio regressivo, retorno elegível: sem auto-unlock, catch-up único, último válido e protegidos preservados. |
| IR-GUI-T10 | S S13/S17; G T23/T24 | Backup antigo exige credencial correspondente; restauração em nova pasta com novas credenciais, guarda confirmada e origem hash idêntico; cofre atual não modificado. |
| IR-GUI-T11 | A §4.1; S §6.3 | Conflito de VaultId em pastas diferentes: GUI não anuncia clone independente; plano revogado ao trocar alvo; substituição indisponível se não homologada. |
| IR-GUI-T12 | S §4.3; G §9 | Recuperar acesso com R válida/inválida; distinção de textos troca de senha, rotação e históricos: nenhuma falsa revogação ou recuperação sem dados. |
| IR-GUI-T13 | A §5.6; G T25 | Erro AEAD/credencial indistinguível usa categoria conjunta; zero sentinelas de caminho/segredo/nome em logs/superfícies públicas. |
| IR-GUI-T14 | G T06–12; A §7.3 | Navegação total por teclado, UIA sem revelar segredo, DPI e alto contraste, p95 ≤100ms de feedback candidato em hardware ratificado, sem UI travada durante 30s de worker simulado. |
| IR-GUI-T15 | §5.3 presente relatório | Teste de compreensão com fixtures: todos distinguem recuperar/restaurar, chave/backup, oculto/lock confirmado e pasta correta; ≥80% completam fluxos simulados sem ajuda. |

Nenhum PASS atual. Testes funcionais, de segurança, falha injetada, usabilidade e integração dependem de autorização futura; registrar ambiente, casos, resultados reais e riscos residuais.

## 11. Decisões requeridas à Direção (recomendações, não aprovações)

| Prioridade | Pergunta | Recomendação 03 |
|---|---|---|
| B | DR-01: Como entregar R e confirmar guarda? | Aprovar condicionalmente canal B de exibição única restrita + reentrada, exceção explícita à proposta A ou exigir alternativa A demonstrada. |
| B | DR-02: Publicar antes da guarda? | Não; staging até confirmar, estado de retomada seguro e terminal após publicação. |
| B | DR-03: Política de restore e identidade? | Credencial histórica para leitura, novas credenciais/raiz, mesma linhagem em pasta nova sem duplicação; adiar clone/substituição até revisão. |
| B | DR-04: Autoridade de ID/revogação/commit? | Core emite ID, controle prioritário, fase cancelável, terminal e recuperação de resultado incerto; zero acessos após revogação. |
| A | DR-05: Catálogo e localização? | Sem histórico persistido por padrão; alias opt-in, diretório de cofre neutro, NTFS local candidato. |
| A | DR-06: Workspace e exclusão? | Principal inicial no commit; exclusão física de cofre fora do escopo; workspace vazio não último somente se aprovado. |
| A | DR-07: Bloqueio/lease? | 5min e gatilhos propostos, reter lease sem segredos no Locked; fechar libera, 5s drenagem candidato sem falso sucesso. |
| A | DR-08: Senha/clipboard/cooldown? | Mín. 12 escalares e máx. 1024 bytes candidatos; sem normalização, colar voluntário, sem cópia automática; cooldown conforme Core. |
| A | DR-09: Backup e verificação/retenção? | 24h condicional desde último automático verificado, 7/4/3 união e protegidos, sem tarefa desbloqueando por trás; configuração a aprovar. |
| A | DR-10: Adaptive e tecnologia? | Manter Adaptive, Auto inicial/Midnight/pt-BR candidatos; Iced 0.14/Windows x64 MSVC a validar, acessibilidade/segredos/eventos/DPI como gates. |
| A | DR-11: Alteração/regeneração/rotação? | Troca e recovery com avisos históricos; regeneração/rotação de raiz só se escopo e protocolo aprovados, caso contrário explicar limite e não mostrar função indisponível. |
| M | DR-12: Fontes/ícones e distribuição? | Fonte sistema, ativos locais licenciados, inventário por versão após aprovação; não redistribuir fonte proprietária sem direito. |

## 12. Handoff e parecer técnico final

A Direção deve reconciliar DR-01…04 antes de considerar homologados contratos de preparação/guarda, restauração, identidade, sessão e operações. As demais decisões precisam ser registradas com limites de escopo e premissas ratificadas. Recomenda-se separar aprovação de desenho de segurança/viabilidade técnica: requisitos e fluxos podem ser ratificados condicionalmente, mas nenhuma garantia funcional deve ser declarada antes dos testes de integração previstos.

**Para 01:** ajustar proposta CreateVault e RestorePlan para sessões/fases/provisionamento, autoridade ID, lease, epoch, revisão, cancelamento e terminal, alinhar catálogo opt-in e workspace inicial. Responder em particular à exceção de R gerada e recuperação de resultado incerto.

**Para 02:** especificar mecanismo viável de R (canal/ownership/reentrada/invalidade), protocolo de guarda/publicação/crash; confirmar formato de diretório e restrições; distinguir níveis de verificação e agenda; definir nova raiz/credenciais e identidade em restauro; esclarecer efeitos históricos e categorias de erro.

**Para 03:** manter G como referência histórica R01; após aprovação formal, revisar wireframes e design system com fluxo/estados aceitos (não nesta etapa). Não alterar docs/CONTRACTS.md, DESIGN_SYSTEM.md, DECISIONS.md ou TASKS.md unilateralmente. Nenhum código, manifesto ou dependência foi alterado. Único novo arquivo: este relatório avulso.

**Parecer técnico:** integração conceitualmente viável, convergente quanto ao Adaptive, arquitetura de autoridade e proteção visual; homologação condicionada aos bloqueadores acima e validação posterior. Não autorizar implementação por este parecer.

**Estado final: parecer entregue — aguardando homologação da Direção Geral.**
