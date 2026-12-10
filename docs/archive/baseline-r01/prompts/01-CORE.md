# MA-FND-001 — 01 — Core & Architecture

## Ordem de serviço — 09/12/2026
Emissor: 00 — General Direction; autorização expressa de Koda. Versão atual V0.0.1; alvo V0.1.0 Foundation. Execute exclusivamente a especificação desta tarefa. Esta ordem substitui a espera por autorização do prompt inicial e a situação anterior em TASKS.md. Não autoriza implementação funcional, instalação de dependências, alteração de manifests, publicação ou execução de outras tarefas.

Leia README.md, AGENTS.md e todos os documentos relevantes em docs/. Preserve MA-DEC-001 a 009: cofres e workspaces; Windows exclusivo; senha por cofre; banco criptografado por cofre; recuperação completa; Open Source (licença específica pendente); Adaptive; Foundation; monólito modular Cargo Workspace. Offline, sem servidor, telemetria ou plugins externos. Notas, agenda e finanças funcionais estão fora do escopo. Não use dados ou credenciais reais. Não trate candidatos tecnológicos ou parâmetros propostos como aprovados.

Trabalho paralelo: não presuma acesso aos outros chats. Registre perguntas e propostas de contrato para a Direção encaminhar. Não altere contratos compartilhados unilateralmente. Use somente documentação de proposta; exemplos em pseudocódigo são permitidos, não código funcional. Se consultar fontes técnicas, registre URLs, versões e data; diferencie evidência documental de testes futuros. Não declare testes executados sem evidência.

Responsável por app/, crates/core/ e proposta de contratos; não escolher unilateralmente banco, criptografia ou design.

## Especificar
1. Grafo de dependências Cargo sem ciclos; fronteiras de domínio, casos de uso, portas e adaptadores; composição no executável. Core independente de Iced e SQL. Avaliar nomes, edição, resolver, MSRV, toolchain Windows, builds reproduzíveis e distribuição offline; recomendar versões com justificativa, sem instalá-las.
2. Modelo de domínio Vault/Workspace/Settings, IDs, invariantes, validação, separação de preferências globais e internas, política de exclusão e metadados visíveis quando bloqueado.
3. Máquina de estados para criar, abrir, desbloquear, bloquear, fechar e trocar cofre; cancelamento, concorrência, suspensão, encerramento, falhas de gravação e recuperação. Propor comportamento de instâncias simultâneas.
4. Contratos semânticos de persistência, recuperação e GUI: entradas, resultados, erros sanitizados, atomicidade, idempotência quando aplicável, propriedade de recursos, tarefas assíncronas e eventos. Nunca expor chaves à GUI. Coordenar 02/03.
5. Estratégia de testes unitários, integração com adaptadores simulados e homologação Windows; proposta de licença e revisão de dependências em conjunto com 02/03.

Arquivo: MA-FND-001-R01-ARCHITECTURE.md. Handoff: contratos e questões para 02/03.

## Entrega obrigatória
Entregue um arquivo Markdown autocontido com ID/revisão R01, resumo, escopo, premissas, alternativas e recomendação fundamentada, decisões pendentes numeradas, contratos propostos (sem homologação), riscos e mitigação, dependências entre departamentos, matriz de testes futuros com critérios objetivos, referências e limitações. Indique arquivos que deverão ser atualizados após aprovação. Inclua um handoff resumido para 00 com perguntas que exigem decisão e estado “especificação entregue — aguardando revisão”. Não avance para implementação nem declare homologação. Se faltar informação, explicite a premissa ou bloqueio; não invente resultados.
