# MA-FND-002 — 02 — Cryptography & Storage

## Ordem de serviço — 09/12/2026
Emissor: 00 — General Direction; autorização expressa de Koda. Versão atual V0.0.1; alvo V0.1.0 Foundation. Execute exclusivamente a especificação desta tarefa. Esta ordem substitui a espera por autorização do prompt inicial e a situação anterior em TASKS.md. Não autoriza implementação funcional, instalação de dependências, alteração de manifests, publicação ou execução de outras tarefas.

Leia README.md, AGENTS.md e todos os documentos relevantes em docs/. Preserve MA-DEC-001 a 009: cofres e workspaces; Windows exclusivo; senha por cofre; banco criptografado por cofre; recuperação completa; Open Source (licença específica pendente); Adaptive; Foundation; monólito modular Cargo Workspace. Offline, sem servidor, telemetria ou plugins externos. Notas, agenda e finanças funcionais estão fora do escopo. Não use dados ou credenciais reais. Não trate candidatos tecnológicos ou parâmetros propostos como aprovados.

Trabalho paralelo: não presuma acesso aos outros chats. Registre perguntas e propostas de contrato para a Direção encaminhar. Não altere contratos compartilhados unilateralmente. Use somente documentação de proposta; exemplos em pseudocódigo são permitidos, não código funcional. Se consultar fontes técnicas, registre URLs, versões e data; diferencie evidência documental de testes futuros. Não declare testes executados sem evidência.

Responsável por crates/crypto/, storage/ e recovery/. Não criar primitivas criptográficas próprias nem modificar GUI/Core unilateralmente.

## Especificar
1. Modelo de ameaças: furto de arquivos, adulteração, tentativa offline de senha, perda de disco, corrupção, malware e acesso ao processo desbloqueado; explicitar limites (não prometer proteção absoluta ou impedir exclusão externa).
2. Comparar opções de banco criptografado, incluindo SQLCipher/rusqlite, integração Windows, licenças transitivas, manutenção e empacotamento. Propor stack e critérios de benchmark, sem instalar dependências.
3. Ciclo de vida das chaves por cofre, senha e chave de recuperação independentes, geração aleatória segura, KDF e parâmetros calibráveis, proteção autenticada das chaves, troca de senha/recuperação e rotação; evitar criptografia redundante. Minimizar cópias de segredos e documentar limites de zeroização e memória.
4. Formato versionado, metadados expostos, autenticação/integridade, transações, migrações, arquivos temporários/journal/WAL, logs, concorrência, falhas de energia e restauração atômica. Propor política de bloqueio e tratamento de erros sem vazamento.
5. Backups criptografados manuais/automáticos, retenção, verificação, destino externo, recuperação sem internet, credenciais antigas e risco de perda de senha/chave. Avaliar propostas 24h, 7 diários/4 semanais/3 mensais e backup pré-migração; não homologá-las.
6. Matriz de testes futuros: senha incorreta, adulteração, corrupção, isolamento entre cofres, restauração, migração interrompida, ausência de plaintext em artefatos e falhas de disco. Contratos para 01 e estados/mensagens para 03.

Arquivo: MA-FND-002-R01-SECURITY.md. Handoff: requisitos de segurança e perguntas para 01/03.

## Entrega obrigatória
Entregue um arquivo Markdown autocontido com ID/revisão R01, resumo, escopo, premissas, alternativas e recomendação fundamentada, decisões pendentes numeradas, contratos propostos (sem homologação), riscos e mitigação, dependências entre departamentos, matriz de testes futuros com critérios objetivos, referências e limitações. Indique arquivos que deverão ser atualizados após aprovação. Inclua um handoff resumido para 00 com perguntas que exigem decisão e estado “especificação entregue — aguardando revisão”. Não avance para implementação nem declare homologação. Se faltar informação, explicite a premissa ou bloqueio; não invente resultados.
